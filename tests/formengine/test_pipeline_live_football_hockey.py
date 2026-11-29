import time

from formengine.adapters.espn import EspnAdapter
from formengine.adapters.kambi import KambiAdapter
from formengine.pipeline import live_football, live_hockey
from formengine.schema import Game, Sport, Team


def _kambi_event(event_id, start_iso, home="Arsenal", away="Chelsea"):
    return {"event": {"id": event_id, "homeName": home, "awayName": away,
                       "start": start_iso, "state": "NOT_STARTED"}}


def test_football_league_shards_cover_every_league_without_overlap_gaps() -> None:
    covered = set()
    for shard_i in range(live_football.LEAGUE_SHARDS):
        covered.update(live_football.current_shard_leagues(shard_i * 30 * 60))
    assert covered == set(live_football.ESPN_LEAGUES)
    assert "usa.1" in covered  # MLS - användaren vill ha den kvar, inte filtrerad bort


def _espn_scoreboard_fixture(now, home="Arsenal", away="Chelsea"):
    upcoming = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    return {"events": [{
        "id": "espn1", "date": upcoming,
        "competitions": [{"competitors": [
            {"homeAway": "home", "team": {"id": "h1", "displayName": home}},
            {"homeAway": "away", "team": {"id": "a1", "displayName": away}},
        ]}],
    }]}


def test_football_build_games_provider_filters_to_current_league_shard() -> None:
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_kambi_event(1, soon)]}
    kambi = KambiAdapter(fetch=lambda u, p: fixture)
    # Ignorerar ligakod i params - matchar oavsett vilken shard väggklockan väljer.
    espn = EspnAdapter(fetch=lambda u, p: _espn_scoreboard_fixture(now))
    games = live_football.build_games_provider(kambi, espn, now=now)()
    assert len(games) == 1  # matchar mot ESPN -> behålls den här cykeln


def test_football_build_games_provider_drops_unmatched_games() -> None:
    """Matcher som inte går att matcha mot NÅGON liga i den här cykelns
    shard filtreras bort (loggas/utvärderas i stället när deras liga roterar
    in, se live_football.py:s shard-kommentar) - inte bara ESPN-historiken."""
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_kambi_event(1, soon, home="Unknown FC", away="Nobody FC")]}
    kambi = KambiAdapter(fetch=lambda u, p: fixture)
    espn = EspnAdapter(fetch=lambda u, p: {"events": []})
    games = live_football.build_games_provider(kambi, espn, now=now)()
    assert games == []


def test_football_build_logs_and_minutes_handles_no_espn_match_gracefully() -> None:
    now = time.time()
    game = Game(id="1", sport=Sport.FOOTBALL, start_ts=now + 3600,
                home=Team(id="1h", name="Unknown FC"), away=Team(id="1a", name="Nobody FC"))

    def fetch(url, params):
        return {"events": []}

    espn = EspnAdapter(fetch)
    logs_provider, minutes_provider = live_football.build_logs_and_minutes(espn, [game], before=now)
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
