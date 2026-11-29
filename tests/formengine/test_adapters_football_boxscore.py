import time

from formengine.adapters.football_boxscore import minutes_from_espn, parse_football_roster
from formengine.schema import Game, Sport, Team

GAME = Game(id="601", sport=Sport.FOOTBALL, start_ts=time.time() - 3600,
            home=Team(id="H", name="Home"), away=Team(id="A", name="Away"))


def _stat(name, value):
    return {"name": name, "value": value}


def _entry(athlete_id, starter=False, subbed_in=False, subbed_out=False, plays=None, stats=None):
    return {
        "athlete": {"id": athlete_id, "displayName": athlete_id},
        "starter": starter, "subbedIn": subbed_in, "subbedOut": subbed_out,
        "plays": plays or [], "stats": stats or [],
    }


def test_minutes_from_espn_full_match_for_starter_not_subbed() -> None:
    assert minutes_from_espn(_entry("p1", starter=True)) == 90.0


def test_minutes_from_espn_starter_subbed_out() -> None:
    entry = _entry("p1", starter=True, subbed_out=True,
                    plays=[{"substitution": True, "clock": {"displayValue": "67'"}}])
    assert minutes_from_espn(entry) == 67.0


def test_minutes_from_espn_substitute_subbed_in() -> None:
    entry = _entry("p2", subbed_in=True,
                    plays=[{"substitution": True, "clock": {"displayValue": "75'"}}])
    assert minutes_from_espn(entry) == 15.0


def test_minutes_from_espn_bench_player_not_used() -> None:
    assert minutes_from_espn(_entry("p3")) == 0.0


def test_minutes_from_espn_unparseable_clock_returns_none() -> None:
    entry = _entry("p1", starter=True, subbed_out=True,
                    plays=[{"substitution": True, "clock": {"displayValue": "halftime"}}])
    assert minutes_from_espn(entry) is None


def test_minutes_from_espn_stoppage_time_clock() -> None:
    entry = _entry("p1", starter=True, subbed_out=True,
                    plays=[{"substitution": True, "clock": {"displayValue": "45'+2'"}}])
    assert minutes_from_espn(entry) == 45.0


def test_parse_football_roster_builds_game_logs_for_played_entries() -> None:
    raw = {"rosters": [
        {"team": {"id": "H"}, "roster": [
            _entry("p1", starter=True, stats=[_stat("totalShots", "4"), _stat("totalGoals", "1")]),
            _entry("p2"),  # satt på bänken, 0 min -> ska inte ge rader
        ]},
        {"team": {"id": "A"}, "roster": [
            _entry("p3", starter=True, stats=[_stat("shotsOnTarget", "2")]),
        ]},
    ]}

    logs = parse_football_roster(raw, GAME)
    p1_logs = {g.stat: g.value for g in logs if g.player_id == "p1"}
    assert p1_logs["shots"] == 4.0
    assert p1_logs["goal"] == 1.0
    assert p1_logs["assist"] == 0.0
    assert not any(g.player_id == "p2" for g in logs)
    p3_logs = [g for g in logs if g.player_id == "p3"]
    assert p3_logs[0].is_home is False
    assert p3_logs[0].opponent_id == "H"


def test_parse_football_roster_ignores_unknown_team() -> None:
    raw = {"rosters": [{"team": {"id": "OTHER"}, "roster": [_entry("p1", starter=True)]}]}
    assert parse_football_roster(raw, GAME) == []


def test_recent_game_logs_for_team_composes_schedule_and_summary() -> None:
    import time as _time

    from formengine.adapters.espn import EspnAdapter
    from formengine.adapters.football_boxscore import recent_game_logs_for_team

    now = _time.time()
    played = _time.strftime("%Y-%m-%dT%H:%M:%SZ", _time.gmtime(now - 3600))
    schedule_fixture = {"events": [{
        "id": "601", "date": played,
        "competitions": [{"status": {"type": {"completed": True}},
                           "competitors": [{"id": "H", "homeAway": "home"},
                                            {"id": "A", "homeAway": "away"}]}],
    }]}
    summary_fixture = {"rosters": [
        {"team": {"id": "H"}, "roster": [_entry("p1", starter=True, stats=[_stat("totalGoals", "2")])]},
    ]}

    def fetch(url, params):
        if "schedule" in url:
            return schedule_fixture
        return summary_fixture

    logs = recent_game_logs_for_team(EspnAdapter(fetch), "eng.1", "H", before=now)
    assert any(g.player_id == "p1" and g.stat == "goal" and g.value == 2.0 for g in logs)
