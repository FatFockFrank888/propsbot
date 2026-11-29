import time

import pytest

from formengine.schema import Book, Game, InjuryStatus, Leg, Odds, PropLine, Sport, Team
from formengine.staking.kelly import StakingConfig
from formengine.staking.leg_stake import stake_legs

GAME = Game(id="g1", sport=Sport.NBA, start_ts=time.time() + 3600,
            home=Team(id="h", name="H"), away=Team(id="a", name="A"))


def _leg(player_id: str, price: float | None = 1.9, probability: float = 0.6) -> Leg:
    odds = (Odds(book=Book.PAF, price=price, fetched_ts=time.time()),) if price is not None else ()
    prop = PropLine(id=f"p:{player_id}", game=GAME, market="points", line=20.5, side="over",
                     player_id=player_id, odds=odds)
    return Leg(prop=prop, hit_rate=0.6, sample_size=10, model_probability=probability,
               expected_minutes=30.0, injury_status=InjuryStatus.AVAILABLE, stable=True)


def test_stake_legs_skips_legs_without_odds() -> None:
    legs = [_leg("p1", price=None), _leg("p2", price=1.9)]
    staked = stake_legs(legs, bankroll=1000.0)
    assert len(staked) == 1
    assert staked[0].leg.prop.player_id == "p2"


def test_stake_legs_respects_per_leg_cap() -> None:
    config = StakingConfig(kelly_fraction=1.0, max_stake_fraction_per_parlay=0.02,
                            max_daily_exposure_fraction=0.5)
    staked = stake_legs([_leg("p1", price=3.0, probability=0.6)], bankroll=1000.0, config=config)
    assert staked[0].stake_fraction == pytest.approx(0.02)
    assert staked[0].stake_amount == pytest.approx(20.0)


def test_stake_legs_caps_total_daily_exposure_across_legs() -> None:
    config = StakingConfig(kelly_fraction=1.0, max_stake_fraction_per_parlay=0.02,
                            max_daily_exposure_fraction=0.03)
    legs = [_leg(f"p{i}", price=3.0, probability=0.6) for i in range(5)]
    staked = stake_legs(legs, bankroll=1000.0, config=config)
    assert sum(s.stake_fraction for s in staked) == pytest.approx(0.03)


def test_stake_legs_records_book_and_odds_used() -> None:
    staked = stake_legs([_leg("p1", price=2.1)], bankroll=1000.0)
    assert staked[0].book is Book.PAF
    assert staked[0].odds == 2.1
