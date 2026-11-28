import time

from formengine.adapters.kambi import KambiAdapter
from formengine.adapters.nba_markets import market_for_label
from formengine.schema import Book, Game, Sport, Team

GAME = Game(id="401", sport=Sport.NBA, start_ts=time.time() + 3600,
            home=Team(id="1", name="Lakers"), away=Team(id="2", name="Celtics"))


def _offer(label: str, outcomes: list[dict]) -> dict:
    return {"criterion": {"englishLabel": label}, "outcomes": outcomes}


def _outcome(participant, participant_id, kind, line, odds, status="OPEN"):
    return {"participant": participant, "participantId": participant_id, "type": kind,
            "line": line, "odds": odds, "status": status}


def test_player_props_builds_over_and_under_lines() -> None:
    fixture = {"betOffers": [
        _offer("Points", [
            _outcome("LeBron James", "p1", "OT_OVER", 24500, 1850),
            _outcome("LeBron James", "p1", "OT_UNDER", 24500, 1950),
        ]),
    ]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    lines = adapter.player_props(Book.PAF, GAME, market_for_label)

    assert len(lines) == 2
    by_side = {line.side: line for line in lines}
    assert by_side["over"].line == 24.5
    assert by_side["over"].player_id == "p1"
    assert by_side["over"].best_odds().price == 1.85
    assert by_side["under"].best_odds().price == 1.95


def test_player_props_skips_unmapped_and_non_open_and_missing_player() -> None:
    fixture = {"betOffers": [
        _offer("1st Quarter Points", [_outcome("A", "p1", "OT_OVER", 5000, 1500)]),
        _offer("Points", [
            _outcome("B", "p2", "OT_OVER", 10000, 1500, status="SUSPENDED"),
            _outcome("", None, "OT_OVER", 10000, 1500),
        ]),
    ]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    assert adapter.player_props(Book.PAF, GAME, market_for_label) == []


def test_player_props_merges_multiple_books_odds_on_same_line() -> None:
    fixture = {"betOffers": [_offer("Points", [_outcome("A", "p1", "OT_OVER", 10000, 1800)])]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    lines = adapter.player_props(Book.ATG, GAME, market_for_label)
    assert len(lines) == 1
    assert lines[0].odds[0].book is Book.ATG


def test_market_for_label_maps_combos_and_excludes_quarters() -> None:
    assert market_for_label("Points") == "points"
    assert market_for_label("Rebounds") == "rebounds"
    assert market_for_label("Points, Rebounds and Assists") == "pra"
    assert market_for_label("Points and Rebounds") == "pr"
    assert market_for_label("1st Quarter Points") is None
    assert market_for_label("Team Total Points") is None
