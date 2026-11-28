import time

from formengine.adapters.espn import EspnAdapter
from formengine.adapters.nba_boxscore import parse_nba_boxscore, recent_game_logs_for_team
from formengine.schema import Game, Sport, Team

GAME = Game(id="401", sport=Sport.NBA, start_ts=time.time() - 3600,
            home=Team(id="H", name="Home"), away=Team(id="A", name="Away"))


def _athlete(player_id, minutes, pts, reb, ast, threes, stl, blk, started=True, dnp=False):
    labels = ["MIN", "PTS", "REB", "AST", "3PT", "STL", "BLK"]
    stats = [minutes, str(pts), str(reb), str(ast), f"{threes}-7", str(stl), str(blk)]
    return {
        "athlete": {"id": player_id, "displayName": f"Player {player_id}"},
        "starter": started, "didNotPlay": dnp, "stats": stats,
    }, labels


def _team_block(team_id: str, athletes: list[tuple[dict, list[str]]]) -> dict:
    labels = athletes[0][1] if athletes else []
    return {"team": {"id": team_id}, "statistics": [{"labels": labels, "athletes": [a for a, _ in athletes]}]}


def test_parse_nba_boxscore_builds_base_and_combo_stats() -> None:
    home_athlete = _athlete("p1", "34:30", 25, 10, 5, 2, 1, 0)
    raw = {"boxscore": {"players": [_team_block("H", [home_athlete]), _team_block("A", [])]}}

    logs = parse_nba_boxscore(raw, GAME)
    by_stat = {g.stat: g.value for g in logs if g.player_id == "p1"}

    assert by_stat["points"] == 25.0
    assert by_stat["rebounds"] == 10.0
    assert by_stat["assists"] == 5.0
    assert by_stat["threes"] == 2.0
    assert by_stat["pra"] == 40.0
    assert by_stat["pr"] == 35.0
    all_logs_p1 = [g for g in logs if g.player_id == "p1"]
    assert all_logs_p1[0].minutes_played == 34.5
    assert all_logs_p1[0].is_home is True
    assert all_logs_p1[0].opponent_id == "A"


def test_parse_nba_boxscore_skips_dnp_and_zero_minutes() -> None:
    dnp = _athlete("p2", "0:00", 0, 0, 0, 0, 0, 0, dnp=True)
    zero_min = _athlete("p3", "0", 0, 0, 0, 0, 0, 0)
    raw = {"boxscore": {"players": [_team_block("H", [dnp, zero_min])]}}

    logs = parse_nba_boxscore(raw, GAME)
    assert logs == []


def test_parse_nba_boxscore_ignores_unknown_team_id() -> None:
    athlete = _athlete("p1", "20", 10, 5, 2, 1, 0, 0)
    raw = {"boxscore": {"players": [_team_block("OTHER_TEAM", [athlete])]}}
    assert parse_nba_boxscore(raw, GAME) == []


def test_recent_game_logs_for_team_composes_schedule_and_summary() -> None:
    now = time.time()
    played = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - 3600))
    schedule_fixture = {"events": [{
        "id": "401", "date": played,
        "competitions": [{"status": {"type": {"completed": True}},
                           "competitors": [{"id": "H", "homeAway": "home"},
                                            {"id": "A", "homeAway": "away"}]}],
    }]}
    athlete = _athlete("p1", "30", 20, 8, 3, 1, 0, 0)
    summary_fixture = {"boxscore": {"players": [_team_block("H", [athlete])]}}

    def fetch(url, params):
        if "schedule" in url:
            return schedule_fixture
        return summary_fixture

    logs = recent_game_logs_for_team(EspnAdapter(fetch), "H", before=now)
    assert any(g.player_id == "p1" and g.stat == "points" and g.value == 20.0 for g in logs)
