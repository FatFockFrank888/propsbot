import time

from formengine.schema import Book, Game, GameLog, InjuryStatus, Sport, Team
from formengine.stats.evaluate import evaluate_leg

GAME = Game(id="g1", sport=Sport.NBA, start_ts=time.time() + 3600,
            home=Team(id="1", name="H"), away=Team(id="2", name="A"))


def _prop(line=20.5, side="over"):
    from formengine.schema import PropLine
    return PropLine(id="p", game=GAME, market="points", line=line, side=side, player_id="pl1")


def _logs(values, stat="points"):
    return [GameLog(game_id=f"g{i}", player_id="pl1", stat=stat, value=v, minutes_played=30.0,
                     is_home=True, opponent_id="opp", game_ts=float(i))
            for i, v in enumerate(values)]


def test_evaluate_leg_qualifies_on_consistent_overperformance() -> None:
    logs = _logs([25, 26, 24, 27, 25, 26, 24, 28, 25, 26])
    leg = evaluate_leg(_prop(line=20.5), logs, InjuryStatus.AVAILABLE, expected_minutes=32.0)
    assert leg.qualifies
    assert leg.hit_rate == 1.0
    assert leg.sample_size == 10
    assert leg.model_probability > 0.9


def test_evaluate_leg_disqualified_when_player_is_out() -> None:
    logs = _logs([25, 26, 24, 27, 25, 26, 24, 28, 25, 26])
    leg = evaluate_leg(_prop(line=20.5), logs, InjuryStatus.OUT, expected_minutes=0.0)
    assert not leg.qualifies
    assert any(f.code == "injury_out" for f in leg.signal_flags)


def test_evaluate_leg_unstable_on_low_sample() -> None:
    logs = _logs([25, 26, 24])
    leg = evaluate_leg(_prop(line=20.5), logs, InjuryStatus.AVAILABLE, expected_minutes=30.0)
    assert not leg.stable
    assert not leg.qualifies


def test_evaluate_leg_handles_no_history_gracefully() -> None:
    leg = evaluate_leg(_prop(line=20.5), [], InjuryStatus.AVAILABLE, expected_minutes=30.0)
    assert leg.sample_size == 0
    assert leg.model_probability == 0.5
    assert not leg.stable
