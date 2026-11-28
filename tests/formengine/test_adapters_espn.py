import time

import pytest

from formengine.adapters.espn import EspnAdapter
from formengine.schema import Sport


def _event(event_id: str, start_iso: str, home="Lakers", away="Celtics") -> dict:
    return {
        "id": event_id,
        "date": start_iso,
        "season": {"slug": "nba"},
        "competitions": [{
            "competitors": [
                {"homeAway": "home", "team": {"id": "1", "displayName": home}},
                {"homeAway": "away", "team": {"id": "2", "displayName": away}},
            ]
        }],
    }


def test_schedule_for_day_parses_home_away_and_start() -> None:
    fixture = {"events": [_event("401", "2026-12-01T00:30:00Z")]}

    def fetch(url, params):
        assert "basketball/nba/scoreboard" in url
        assert params == {"dates": "20261201"}
        return fixture

    games = EspnAdapter(fetch).schedule_for_day(Sport.NBA, "20261201")
    assert len(games) == 1
    g = games[0]
    assert g.id == "401"
    assert g.home.name == "Lakers"
    assert g.away.name == "Celtics"
    assert g.sport is Sport.NBA


def test_schedule_for_day_skips_events_missing_a_side() -> None:
    broken = {
        "id": "402",
        "date": "2026-12-01T00:30:00Z",
        "competitions": [{"competitors": [{"homeAway": "home", "team": {"id": "1", "displayName": "X"}}]}],
    }

    def fetch(url, params):
        return {"events": [broken]}

    assert EspnAdapter(fetch).schedule_for_day(Sport.NBA, "20261201") == []


def test_schedule_for_day_returns_empty_on_no_data() -> None:
    assert EspnAdapter(lambda u, p: None).schedule_for_day(Sport.NBA, "20261201") == []


def test_football_requires_explicit_league_code() -> None:
    with pytest.raises(ValueError):
        EspnAdapter(lambda u, p: None).schedule_for_day(Sport.FOOTBALL, "20261201")


def test_football_uses_soccer_path_with_league_code() -> None:
    def fetch(url, params):
        assert "soccer/eng.1/scoreboard" in url
        return {"events": []}

    EspnAdapter(fetch).schedule_for_day(Sport.FOOTBALL, "20261201", league="eng.1")


def test_schedule_merges_two_days_and_filters_to_window() -> None:
    now = time.time()
    soon_iso = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    far_iso = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 100 * 3600))

    fixtures = {
        "day0": {"events": [_event("1", soon_iso)]},
        "day1": {"events": [_event("2", far_iso)]},
    }
    calls = {"n": 0}

    def fetch(url, params):
        calls["n"] += 1
        return fixtures["day0"] if calls["n"] == 1 else fixtures["day1"]

    games = EspnAdapter(fetch).schedule(Sport.NBA, hours_ahead=24, now=now)
    ids = {g.id for g in games}
    assert ids == {"1"}


def test_schedule_dedupes_game_seen_on_both_days() -> None:
    now = time.time()
    soon_iso = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_event("1", soon_iso)]}

    games = EspnAdapter(lambda u, p: fixture).schedule(Sport.NBA, hours_ahead=24, now=now)
    assert len(games) == 1
