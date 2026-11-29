import time

from formengine.adapters.espn import EspnAdapter
from formengine.schema import Sport


def _schedule_event(event_id: str, date_iso: str, team_id: str, opp_id: str,
                     completed: bool, is_home: bool) -> dict:
    return {
        "id": event_id,
        "date": date_iso,
        "competitions": [{
            "status": {"type": {"completed": completed}},
            "competitors": [
                {"id": team_id, "homeAway": "home" if is_home else "away"},
                {"id": opp_id, "homeAway": "away" if is_home else "home"},
            ],
        }],
    }


def test_completed_team_games_filters_completed_and_before_cutoff() -> None:
    now = time.time()
    past = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - 3600))
    future = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [
        _schedule_event("1", past, "T1", "T2", completed=True, is_home=True),
        _schedule_event("2", future, "T1", "T2", completed=True, is_home=False),  # inte spelad än
        _schedule_event("3", past, "T1", "T2", completed=False, is_home=True),  # inte avslutad
    ]}

    rows = EspnAdapter(lambda u, p: fixture).completed_team_games(Sport.NBA, "T1", before=now)

    assert len(rows) == 1
    start, event_id, opponent_id, is_home = rows[0]
    assert event_id == "1"
    assert opponent_id == "T2"
    assert is_home is True


def test_completed_team_games_sorted_newest_first_and_respects_max_games() -> None:
    now = time.time()
    older = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - 10 * 3600))
    newer = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - 1 * 3600))
    fixture = {"events": [
        _schedule_event("old", older, "T1", "T2", completed=True, is_home=True),
        _schedule_event("new", newer, "T1", "T2", completed=True, is_home=False),
    ]}

    rows = EspnAdapter(lambda u, p: fixture).completed_team_games(Sport.NBA, "T1", before=now, max_games=1)
    assert len(rows) == 1
    assert rows[0][1] == "new"


def test_completed_team_games_empty_on_no_data() -> None:
    assert EspnAdapter(lambda u, p: None).completed_team_games(Sport.NBA, "T1", before=time.time()) == []


def test_summary_requests_correct_path_and_event_param() -> None:
    def fetch(url, params):
        assert "basketball/nba/summary" in url
        assert params == {"event": "123"}
        return {"ok": True}

    assert EspnAdapter(fetch).summary(Sport.NBA, "123") == {"ok": True}
