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


def test_build_logs_and_minutes_dedupes_shared_games_between_two_teams_in_cycle() -> None:
    game = Game(id="g1", sport=Sport.NBA, start_ts=time.time() + 3600,
                home=Team(id="H", name="Home"), away=Team(id="A", name="Away"))
    now = time.time()
    played = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - 3600))
    schedule_fixture = {"events": [{
        "id": "shared_game", "date": played,
        "competitions": [{"status": {"type": {"completed": True}},
                           "competitors": [{"id": "H", "homeAway": "home"},
                                            {"id": "A", "homeAway": "away"}]}],
    }]}
    box_labels = ["MIN", "PTS", "REB", "AST", "3PT", "STL", "BLK"]
    summary_fixture = {"boxscore": {"players": [
        {"team": {"id": "H"}, "statistics": [{"labels": box_labels, "athletes": [
            {"athlete": {"id": "p1"}, "didNotPlay": False, "stats": ["30", "20", "5", "3", "2-5", "1", "0"]},
        ]}]},
    ]}}

    def fetch(url, params):
        return schedule_fixture if "schedule" in url else summary_fixture

    espn = EspnAdapter(fetch)
    logs_provider, minutes_provider = build_logs_and_minutes(espn, [game], before=now)

    p1_logs = logs_provider("p1", "points")
    # H och A hämtas var för sig men delar samma match - p1 (i H:s roster) ska
    # bara finnas en gång per stat, inte dubbelt.
    assert sum(1 for g in p1_logs if g.stat == "points") == 1
    assert minutes_provider(type("P", (), {"player_id": "p1"})()) == 30.0


def test_build_injury_provider_delegates_to_espn() -> None:
    fixture = {"injuries": [{"injuries": [
        {"athlete": {"displayName": "X Y"}, "status": "Out"},
    ]}]}
    espn = EspnAdapter(lambda u, p: fixture)
    injuries = build_injury_provider(espn)()
    assert injuries["xy"][0] is InjuryStatus.OUT
