import time

from formengine.adapters.nhl_boxscore import parse_nhl_boxscore
from formengine.adapters.nhl_markets import market_for_label
from formengine.schema import Game, Sport, Team

GAME = Game(id="701", sport=Sport.HOCKEY, start_ts=time.time() - 3600,
            home=Team(id="H", name="Home"), away=Team(id="A", name="Away"))


def test_market_for_label_maps_core_markets_and_excludes_periods() -> None:
    assert market_for_label("Points") == ("points", None)
    assert market_for_label("Goals") == ("goals", None)
    assert market_for_label("Assists") == ("assists", None)
    assert market_for_label("Shots on Goal") == ("shots_on_goal", None)
    assert market_for_label("1st Period Goals") is None


def test_parse_nhl_boxscore_builds_logs_for_players_with_toi() -> None:
    labels = ["TOI", "G", "A", "PTS", "SOG"]
    athlete = {"athlete": {"id": "p1", "displayName": "p1"}, "didNotPlay": False,
               "stats": ["18:30", "1", "2", "3", "4"]}
    raw = {"boxscore": {"players": [
        {"team": {"id": "H"}, "statistics": [{"labels": labels, "athletes": [athlete]}]},
    ]}}

    logs = parse_nhl_boxscore(raw, GAME)
    by_stat = {g.stat: g.value for g in logs}
    assert by_stat["goals"] == 1.0
    assert by_stat["points"] == 3.0
    assert logs[0].minutes_played == 18.5
    assert logs[0].opponent_id == "A"


def test_parse_nhl_boxscore_skips_zero_toi_and_dnp() -> None:
    labels = ["TOI", "G", "A", "PTS", "SOG"]
    dnp = {"athlete": {"id": "p1", "displayName": "p1"}, "didNotPlay": True,
           "stats": ["0:00", "0", "0", "0", "0"]}
    zero = {"athlete": {"id": "p2", "displayName": "p2"}, "didNotPlay": False,
            "stats": ["0:00", "0", "0", "0", "0"]}
    raw = {"boxscore": {"players": [
        {"team": {"id": "H"}, "statistics": [{"labels": labels, "athletes": [dnp, zero]}]},
    ]}}
    assert parse_nhl_boxscore(raw, GAME) == []
