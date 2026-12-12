"""NBA LIVE-spärren (nba.live_blocked_markets): vilka marknader som inte får LIVE-spel."""
import json

from propsbot.nba import live_blocked_markets


def write(tmp_path, d):
    (tmp_path / "nba_utvardering.json").write_text(json.dumps(d), encoding="utf-8")


def test_follows_market_status_not_model_test(tmp_path):
    write(tmp_path, {"status_marknad": {"points": "degraded", "rebounds": "ok"}, "status": {"assists": "degraded"}})
    assert live_blocked_markets(tmp_path, {}) == {"points"}


def test_empty_market_status_does_not_fall_back(tmp_path):
    write(tmp_path, {"status_marknad": {}, "status": {"points": "degraded"}})
    assert live_blocked_markets(tmp_path, {}) == set()


def test_old_file_without_key_uses_model_test(tmp_path):
    write(tmp_path, {"status": {"points": "degraded", "threes": "osäker"}})
    assert live_blocked_markets(tmp_path, {}) == {"points"}


def test_missing_or_broken_file_and_switch_off(tmp_path):
    assert live_blocked_markets(tmp_path, {}) == set()
    (tmp_path / "nba_utvardering.json").write_text("{trasig", encoding="utf-8")
    assert live_blocked_markets(tmp_path, {}) == set()
    write(tmp_path, {"status_marknad": {"points": "degraded"}})
    assert live_blocked_markets(tmp_path, {"live_block_degraded": False}) == set()
