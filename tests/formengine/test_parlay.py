import time

import pytest

from formengine.parlay import correlation, quality_gate
from formengine.parlay.builder import build_parlays
from formengine.schema import (
    Book,
    Game,
    InjuryStatus,
    Leg,
    Odds,
    PropLine,
    Sport,
    Team,
)


def _game(game_id: str) -> Game:
    return Game(id=game_id, sport=Sport.NBA, start_ts=time.time() + 3600,
                home=Team(id=f"{game_id}h", name="H"), away=Team(id=f"{game_id}a", name="A"))


def _leg(game_id: str, player_id: str, price: float = 1.9, hit_rate_val: float = 0.7,
         sample_size: int = 10, stable: bool = True, injury_status=InjuryStatus.AVAILABLE,
         model_probability: float = 0.65) -> Leg:
    game = _game(game_id)
    prop = PropLine(id=f"{game_id}:{player_id}", game=game, market="points", line=20.5, side="over",
                     player_id=player_id, odds=(Odds(book=Book.PAF, price=price, fetched_ts=time.time()),))
    return Leg(prop=prop, hit_rate=hit_rate_val, sample_size=sample_size,
               model_probability=model_probability, expected_minutes=30.0,
               injury_status=injury_status, stable=stable)


def test_quality_gate_rejects_low_hit_rate_or_sample_or_disqualified() -> None:
    assert quality_gate.passes_quality_gate(_leg("g1", "p1"))
    assert not quality_gate.passes_quality_gate(_leg("g1", "p1", hit_rate_val=0.4))
    assert not quality_gate.passes_quality_gate(_leg("g1", "p1", sample_size=3))
    assert not quality_gate.passes_quality_gate(_leg("g1", "p1", injury_status=InjuryStatus.OUT))


def test_correlation_flags_same_game_and_same_player() -> None:
    a = _leg("g1", "p1")
    b = _leg("g1", "p2")  # samma match, annan spelare
    c = _leg("g2", "p1")  # annan match, samma spelare (orealistiskt men ska ändå flaggas)
    d = _leg("g3", "p3")
    assert correlation.is_correlated(a, b)
    assert correlation.is_correlated(a, c)
    assert not correlation.is_correlated(a, d)
    assert correlation.has_any_correlation((a, b, d))
    assert not correlation.has_any_correlation((a, d))


def test_build_parlays_only_produces_2_and_3_legs() -> None:
    legs = [_leg(f"g{i}", f"p{i}") for i in range(4)]
    parlays = build_parlays(legs)
    sizes = {p.size for p in parlays}
    assert sizes <= {2, 3}
    assert any(p.size == 2 for p in parlays)
    assert any(p.size == 3 for p in parlays)


def test_build_parlays_excludes_correlated_combinations() -> None:
    a = _leg("g1", "p1")
    b = _leg("g1", "p2")  # samma match som a
    c = _leg("g2", "p3")
    parlays = build_parlays([a, b, c], sizes=(2,))
    leg_pairs = [{leg.prop.player_id for leg in p.legs} for p in parlays]
    assert {"p1", "p2"} not in leg_pairs  # a+b korrelerade, ska vara bortfiltrerat
    assert {"p1", "p3"} in leg_pairs


def test_build_parlays_rejects_disallowed_sizes() -> None:
    legs = [_leg(f"g{i}", f"p{i}") for i in range(4)]
    with pytest.raises(ValueError):
        build_parlays(legs, sizes=(1,))
    with pytest.raises(ValueError):
        build_parlays(legs, sizes=(4,))


def test_build_parlays_skips_legs_without_odds_for_requested_book() -> None:
    a = _leg("g1", "p1")
    b = _leg("g2", "p2")
    parlays = build_parlays([a, b], sizes=(2,), book=Book.ATG)  # legs har bara PAF-odds
    assert parlays == []


def test_build_parlays_combines_probability_and_odds_as_product() -> None:
    a = _leg("g1", "p1", price=1.9, model_probability=0.6)
    b = _leg("g2", "p2", price=2.0, model_probability=0.5)
    parlays = build_parlays([a, b], sizes=(2,))
    assert len(parlays) == 1
    parlay = parlays[0]
    assert parlay.combined_decimal_odds == pytest.approx(3.8)
    assert parlay.combined_probability == pytest.approx(0.3)


def test_build_parlays_excludes_unqualifying_legs() -> None:
    weak = _leg("g1", "p1", hit_rate_val=0.3)
    good = _leg("g2", "p2")
    assert build_parlays([weak, good], sizes=(2,)) == []


def test_build_parlays_caps_pool_and_output_size_for_large_slates() -> None:
    """Bugg hittad i riktig körning (28/11): 849 ben gav 585 000 "parlayer",
    vilket spädde ut insatsen per parlay till praktiskt taget noll (dagstaket
    delas på alla). Med gott om ben ska bara ett litet, rankat urval komma ut."""
    legs = [_leg(f"g{i}", f"p{i}", model_probability=0.5 + (i % 20) * 0.01) for i in range(80)]
    parlays = build_parlays(legs, max_legs_considered=30, max_parlays=10)
    assert len(parlays) <= 10
    # Resultatet ska vara rankat fallande efter förväntat värde.
    evs = [p.combined_probability * p.combined_decimal_odds for p in parlays]
    assert evs == sorted(evs, reverse=True)


def test_build_parlays_small_slate_unaffected_by_caps() -> None:
    legs = [_leg(f"g{i}", f"p{i}") for i in range(4)]
    parlays = build_parlays(legs, sizes=(2,), max_legs_considered=30, max_parlays=10)
    assert len(parlays) > 0
    assert len(parlays) <= 10
