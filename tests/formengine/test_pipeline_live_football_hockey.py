import time

from formengine.adapters.espn import EspnAdapter
from formengine.adapters.kambi import KambiAdapter
from formengine.pipeline import live_football, live_hockey
from formengine.schema import Sport


def _kambi_event(event_id, start_iso, home="Arsenal", away="Chelsea"):
    return {"event": {"id": event_id, "homeName": home, "awayName": away,
                       "start": start_iso, "state": "NOT_STARTED"}}


def test_football_build_games_provider_merges_across_books() -> None:
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_kambi_event(1, soon)]}
    kambi = KambiAdapter(fetch=lambda u, p: fixture)
    games = live_football.build_games_provider(kambi)()
    assert len(games) == 1


def test_football_build_logs_and_minutes_handles_no_espn_match_gracefully() -> None:
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_kambi_event(1, soon, home="Unknown FC", away="Nobody FC")]}
    kambi = KambiAdapter(fetch=lambda u, p: fixture)
    games = live_football.build_games_provider(kambi)()

    def fetch(url, params):
        return {"events": []}

    espn = EspnAdapter(fetch)
    logs_provider, minutes_provider = live_football.build_logs_and_minutes(espn, games, before=now)
    assert logs_provider("anyone", "shots") == []
    assert minutes_provider(type("P", (), {"player_id": "anyone"})()) is None


def test_football_build_injury_provider_merges_leagues() -> None:
    fixture = {"injuries": [{"injuries": [{"athlete": {"displayName": "A B"}, "status": "Out"}]}]}
    espn = EspnAdapter(lambda u, p: fixture)
    injuries = live_football.build_injury_provider(espn)()
    assert injuries["ab"][0].value == "out"


def test_hockey_build_games_provider_merges_across_books() -> None:
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_kambi_event(1, soon, home="Bruins", away="Rangers")]}
    kambi = KambiAdapter(fetch=lambda u, p: fixture)
    games = live_hockey.build_games_provider(kambi)()
    assert len(games) == 1


def test_hockey_build_logs_and_minutes_handles_no_espn_match_gracefully() -> None:
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_kambi_event(1, soon, home="Unknown HC", away="Nobody HC")]}
    kambi = KambiAdapter(fetch=lambda u, p: fixture)
    games = live_hockey.build_games_provider(kambi)()

    def fetch(url, params):
        return {"events": []}

    espn = EspnAdapter(fetch)
    logs_provider, minutes_provider = live_hockey.build_logs_and_minutes(espn, games, before=now)
    assert logs_provider("anyone", "goals") == []
    assert minutes_provider(type("P", (), {"player_id": "anyone"})()) is None
