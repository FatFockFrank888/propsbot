import time

from formengine.adapters.espn import EspnAdapter
from formengine.adapters.kambi import KambiAdapter
from formengine.pipeline.live_nba import (
    build_games_provider,
    build_injury_provider,
    build_logs_and_minutes,
    build_props_provider,
)
from formengine.schema import Game, GameLog, InjuryStatus, Sport, Team


def _kambi_event(event_id, start_iso):
    return {"event": {"id": event_id, "homeName": "H", "awayName": "A",
                       "start": start_iso, "state": "NOT_STARTED"}}


def test_build_games_provider_merges_across_books_without_duplicates() -> None:
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_kambi_event(1, soon)]}
    kambi = KambiAdapter(fetch=lambda u, p: fixture)
    games = build_games_provider(kambi)()
    assert len(games) == 1  # samma event-id från alla tre bolag -> en match


def test_build_props_provider_merges_odds_across_books() -> None:
    game = Game(id="1", sport=Sport.NBA, start_ts=time.time() + 3600,
                home=Team(id="1h", name="H"), away=Team(id="1a", name="A"))
    fixture = {"betOffers": [{
        "criterion": {"englishLabel": "Points"},
        "outcomes": [{"participant": "A", "participantId": "p1", "type": "OT_OVER",
                      "line": 20500, "odds": 1900, "status": "OPEN"}],
    }]}
    kambi = KambiAdapter(fetch=lambda u, p: fixture)
    props = build_props_provider(kambi)(game)
    assert len(props) == 1
    assert len(props[0].odds) == 3  # samma pris från alla tre bolag, slås ihop


def test_build_logs_and_minutes_resolves_espn_ids_and_dedupes_shared_games() -> None:
    now = time.time()
    # Kambi-matchen har bara interna platshållar-lag-id:n ("g1:home"/"g1:away") -
    # ESPN:s RIKTIGA lag-id:n ("101"/"102") måste slås upp via namn+tid.
    game = Game(id="g1", sport=Sport.NBA, start_ts=now + 3600,
                home=Team(id="g1:home", name="Home Team"), away=Team(id="g1:away", name="Away Team"))

    upcoming = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600 + 300))
    scoreboard_fixture = {"events": [{
        "id": "upcoming_game", "date": upcoming,
        "competitions": [{"competitors": [
            {"homeAway": "home", "team": {"id": "101", "displayName": "Home Team"}},
            {"homeAway": "away", "team": {"id": "102", "displayName": "Away Team"}},
        ]}],
    }]}
    played = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - 3600))
    team_schedule_fixture = {"events": [{
        "id": "shared_game", "date": played,
        "competitions": [{"status": {"type": {"completed": True}},
                           "competitors": [{"id": "101", "homeAway": "home"},
                                            {"id": "102", "homeAway": "away"}]}],
    }]}
    box_labels = ["MIN", "PTS", "REB", "AST", "3PT", "STL", "BLK"]
    summary_fixture = {"boxscore": {"players": [
        {"team": {"id": "101"}, "statistics": [{"labels": box_labels, "athletes": [
            {"athlete": {"id": "espn123", "displayName": "p1"}, "didNotPlay": False,
             "stats": ["30", "20", "5", "3", "2-5", "1", "0"]},
        ]}]},
    ]}}

    def fetch(url, params):
        if "scoreboard" in url:
            return scoreboard_fixture
        if "/schedule" in url:
            return team_schedule_fixture
        return summary_fixture

    espn = EspnAdapter(fetch)
    logs_provider, minutes_provider = build_logs_and_minutes(espn, [game], before=now)

    p1_logs = logs_provider("p1", "points")
    # Team 101 och 102 hämtas var för sig men delar samma match - p1 (i 101:s
    # roster) ska bara finnas en gång per stat, inte dubbelt.
    assert sum(1 for g in p1_logs if g.stat == "points") == 1
    assert minutes_provider(type("P", (), {"player_id": "p1"})()) == 30.0


def test_build_logs_and_minutes_skips_games_with_no_espn_match() -> None:
    now = time.time()
    game = Game(id="g1", sport=Sport.NBA, start_ts=now + 3600,
                home=Team(id="g1:home", name="Unknown Team"), away=Team(id="g1:away", name="Other Team"))

    def fetch(url, params):
        return {"events": []}

    espn = EspnAdapter(fetch)
    logs_provider, minutes_provider = build_logs_and_minutes(espn, [game], before=now)
    assert logs_provider("anyone", "points") == []
    assert minutes_provider(type("P", (), {"player_id": "anyone"})()) is None


def test_build_injury_provider_delegates_to_espn() -> None:
    fixture = {"injuries": [{"injuries": [
        {"athlete": {"displayName": "X Y"}, "status": "Out"},
    ]}]}
    espn = EspnAdapter(lambda u, p: fixture)
    injuries = build_injury_provider(espn)()
    assert injuries["xy"][0] is InjuryStatus.OUT


def test_build_games_provider_survives_one_book_network_failure() -> None:
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_kambi_event(1, soon)]}

    def fetch(url, params):
        if "/paf/" in url:
            raise RuntimeError("timeout")
        return fixture

    kambi = KambiAdapter(fetch=fetch)
    games = build_games_provider(kambi)()
    assert len(games) == 1  # svenskaspel/atg svarade trots att paf kraschade


def test_build_games_provider_returns_empty_when_all_books_fail() -> None:
    def fetch(url, params):
        raise RuntimeError("timeout")

    kambi = KambiAdapter(fetch=fetch)
    assert build_games_provider(kambi)() == []


def test_build_props_provider_survives_one_book_network_failure() -> None:
    game = Game(id="1", sport=Sport.NBA, start_ts=time.time() + 3600,
                home=Team(id="1h", name="H"), away=Team(id="1a", name="A"))
    fixture = {"betOffers": [{
        "criterion": {"englishLabel": "Points"},
        "outcomes": [{"participant": "A", "participantId": "p1", "type": "OT_OVER",
                      "line": 20500, "odds": 1900, "status": "OPEN"}],
    }]}

    def fetch(url, params):
        if "/atg/" in url:
            raise RuntimeError("timeout")
        return fixture

    kambi = KambiAdapter(fetch=fetch)
    props = build_props_provider(kambi)(game)
    assert len(props) == 1
    assert len(props[0].odds) == 2  # paf + svenskaspel, atg kraschade
