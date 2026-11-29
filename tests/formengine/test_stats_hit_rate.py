from formengine.schema import GameLog
from formengine.stats.hit_rate import filter_logs, hit_rate, hit_rate_windows, signal_flags_for


def _log(player, value, ts, is_home=True, stat="points") -> GameLog:
    return GameLog(game_id=f"g{ts}", player_id=player, stat=stat, value=value,
                    minutes_played=30.0, is_home=is_home, opponent_id="opp", game_ts=ts)


def test_hit_rate_over_counts_and_excludes_push() -> None:
    logs = [_log("p1", 25, 1), _log("p1", 20, 2), _log("p1", 24.5, 3), _log("p1", 24.5, 4)]
    rate, n = hit_rate(logs, line=24.5, side="over")
    assert n == 2  # de två push-raderna (==24.5) exkluderas
    assert rate == 0.5


def test_hit_rate_under_side() -> None:
    logs = [_log("p1", 10, 1), _log("p1", 30, 2)]
    rate, n = hit_rate(logs, line=20, side="under")
    assert n == 2
    assert rate == 0.5


def test_hit_rate_empty_returns_zero() -> None:
    assert hit_rate([], line=10, side="over") == (0.0, 0)


def test_filter_logs_sorts_newest_first_and_applies_window() -> None:
    logs = [_log("p1", 1, ts) for ts in (1, 5, 3)]
    rows = filter_logs(logs, player_id="p1", stat="points", window=2)
    assert [g.game_ts for g in rows] == [5, 3]


def test_filter_logs_filters_by_player_stat_and_home() -> None:
    logs = [_log("p1", 1, 1, is_home=True), _log("p1", 1, 2, is_home=False), _log("p2", 1, 3)]
    rows = filter_logs(logs, player_id="p1", stat="points", is_home=True)
    assert len(rows) == 1 and rows[0].game_ts == 1


def test_hit_rate_windows_includes_expected_keys() -> None:
    logs = [_log("p1", 25, ts) for ts in range(1, 11)]
    out = hit_rate_windows(logs, "p1", "points", line=20, side="over")
    assert set(out) == {"l5", "l10", "l20", "season", "home", "away"}
    assert out["l5"] == (1.0, 5)
    assert out["away"] == (0.0, 0)


def test_signal_flags_for_flags_strong_and_weak_windows() -> None:
    windows = {"l5": (0.8, 5), "l10": (0.3, 10), "home": (0.5, 2)}
    flags = signal_flags_for(windows)
    codes = {f.code for f in flags}
    assert "hit_rate_l5" in codes
    assert "hit_rate_l10_weak" in codes
    assert "hit_rate_home" not in codes and "hit_rate_home_weak" not in codes
