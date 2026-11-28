from formengine.stats.minutes import (
    back_to_back_minutes,
    blowout_minutes,
    p_blowout,
    redistribute_for_absence,
)


def test_p_blowout_increases_with_lopsided_margin() -> None:
    assert p_blowout(20.0) > p_blowout(0.0)
    assert p_blowout(-20.0) > p_blowout(0.0)


def test_blowout_minutes_preserves_team_total_and_shifts_bench() -> None:
    baseline = {"starter": 36.0, "bench": 10.0}
    out = blowout_minutes(baseline, expected_margin_home=20.0)
    assert out["starter"] < baseline["starter"]
    assert out["bench"] > baseline["bench"]
    assert abs(sum(out.values()) - sum(baseline.values())) < 1e-6


def test_blowout_minutes_noop_when_margin_none_or_close_game() -> None:
    baseline = {"starter": 36.0, "bench": 10.0}
    assert blowout_minutes(baseline, None) == baseline
    assert blowout_minutes(baseline, 0.0) == baseline


def test_back_to_back_minutes_shifts_from_starters_to_bench() -> None:
    baseline = {"starter": 36.0, "bench": 10.0}
    out = back_to_back_minutes(baseline, is_back_to_back=True)
    assert out["starter"] < baseline["starter"]
    assert out["bench"] > baseline["bench"]
    assert abs(sum(out.values()) - sum(baseline.values())) < 1e-6
    assert back_to_back_minutes(baseline, is_back_to_back=False) == baseline


def test_redistribute_for_absence_moves_minutes_to_boost_pool() -> None:
    baseline = {"out_player": 30.0, "backup_a": 10.0, "backup_b": 10.0}
    out = redistribute_for_absence(baseline, {"out_player"}, {"backup_a": 2.0, "backup_b": 1.0})
    assert "out_player" not in out
    assert out["backup_a"] > out["backup_b"]
    assert abs(sum(out.values()) - sum(baseline.values())) < 1e-6


def test_redistribute_for_absence_caps_at_max_minutes() -> None:
    baseline = {"out_player": 40.0, "backup": 45.0}
    out = redistribute_for_absence(baseline, {"out_player"}, {"backup": 1.0})
    assert out["backup"] <= 48.0
