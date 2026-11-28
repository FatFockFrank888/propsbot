import time

from formengine.adapters.football_markets import market_for_label as football_market_for_label
from formengine.adapters.kambi import KambiAdapter
from formengine.adapters.nba_markets import market_for_label as nba_market_for_label
from formengine.schema import Book, Game, Sport, Team

NBA_GAME = Game(id="401", sport=Sport.NBA, start_ts=time.time() + 3600,
                 home=Team(id="1", name="Lakers"), away=Team(id="2", name="Celtics"))
FOOTBALL_GAME = Game(id="501", sport=Sport.FOOTBALL, start_ts=time.time() + 3600,
                      home=Team(id="1", name="Arsenal"), away=Team(id="2", name="Chelsea"))


def _offer(label: str, outcomes: list[dict]) -> dict:
    return {"criterion": {"englishLabel": label}, "outcomes": outcomes}


def _outcome(participant, participant_id, kind, line, odds, status="OPEN"):
    row = {"participant": participant, "participantId": participant_id, "type": kind,
           "odds": odds, "status": status}
    if line is not None:
        row["line"] = line
    return row


# ---------------------------------------------------------------- NBA (over/under-par)

def test_nba_player_props_builds_over_and_under_lines() -> None:
    fixture = {"betOffers": [
        _offer("Points", [
            _outcome("LeBron James", "p1", "OT_OVER", 24500, 1850),
            _outcome("LeBron James", "p1", "OT_UNDER", 24500, 1950),
        ]),
    ]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    lines = adapter.player_props(Book.PAF, NBA_GAME, nba_market_for_label, integer_line_policy="skip")

    assert len(lines) == 2
    by_side = {line.side: line for line in lines}
    assert by_side["over"].line == 24.5
    assert by_side["over"].player_id == "lebron james"  # name_key, inte Kambis participantId
    assert by_side["over"].best_odds().price == 1.85
    assert by_side["under"].best_odds().price == 1.95


def test_nba_player_props_skips_unmapped_and_non_open_and_missing_player() -> None:
    fixture = {"betOffers": [
        _offer("1st Quarter Points", [_outcome("A", "p1", "OT_OVER", 5000, 1500)]),
        _offer("Points", [
            _outcome("B", "p2", "OT_OVER", 10500, 1500, status="SUSPENDED"),
            _outcome("", None, "OT_OVER", 10500, 1500),
        ]),
    ]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    assert adapter.player_props(Book.PAF, NBA_GAME, nba_market_for_label, integer_line_policy="skip") == []


def test_nba_player_props_skips_integer_lines_as_push_risk() -> None:
    """Dokumenterad NBA-regel (propsbot/nba.py:139-144): en heltalslinje kan
    sluta i push - att flytta den till N-0,5 överskattade tidigare sannolikheten."""
    fixture = {"betOffers": [_offer("Points", [_outcome("A", "p1", "OT_OVER", 10000, 1800)])]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    assert adapter.player_props(Book.PAF, NBA_GAME, nba_market_for_label, integer_line_policy="skip") == []


def test_nba_player_props_merges_multiple_books_odds_on_same_line() -> None:
    fixture = {"betOffers": [_offer("Points", [_outcome("A", "p1", "OT_OVER", 10500, 1800)])]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    lines = adapter.player_props(Book.ATG, NBA_GAME, nba_market_for_label, integer_line_policy="skip")
    assert len(lines) == 1
    assert lines[0].odds[0].book is Book.ATG


def test_nba_market_for_label_maps_combos_and_excludes_quarters() -> None:
    assert nba_market_for_label("Points") == ("points", None)
    assert nba_market_for_label("Rebounds") == ("rebounds", None)
    assert nba_market_for_label("Points, Rebounds and Assists") == ("pra", None)
    assert nba_market_for_label("Points and Rebounds") == ("pr", None)
    assert nba_market_for_label("1st Quarter Points") is None
    assert nba_market_for_label("Team Total Points") is None


# -------------------------------------------------------- fotboll (trösklar/målskytt)

def test_football_market_for_label_extracts_embedded_line() -> None:
    assert football_market_for_label("Player's shots on target") == ("shots_on_target", None)
    assert football_market_for_label("To have 2+ shots") == ("shots", 1.5)
    assert football_market_for_label("To score") == ("goal", 0.5)
    # "assist" ger ingen fast linje från market_map (ingen siffra i labeln) -
    # fallback till 0,5 sker i KambiAdapter._outcome_line, inte här.
    assert football_market_for_label("To give an assist") == ("assist", None)
    assert football_market_for_label("Player's fouls conceded") == ("fouls", None)
    assert football_market_for_label("To be booked") is None
    assert football_market_for_label("First Goalscorer") is None


def test_football_player_props_goalscorer_style_single_outcome_uses_label_line() -> None:
    """Målskytt-marknader har EN utfallsrad per spelare, inget eget outcome.line -
    linjen (0,5) kommer från criterion-labeln via market_map."""
    fixture = {"betOffers": [_offer("To score", [_outcome("Bukayo Saka", "p1", "", None, 2200)])]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    lines = adapter.player_props(Book.SVENSKA_SPEL, FOOTBALL_GAME, football_market_for_label)

    assert len(lines) == 1
    assert lines[0].market == "goal"
    assert lines[0].line == 0.5
    assert lines[0].side == "over"
    assert lines[0].best_odds().price == 2.2


def test_football_player_props_threshold_market_uses_embedded_line_when_no_outcome_line() -> None:
    fixture = {"betOffers": [_offer("To have 2+ shots", [_outcome("A", "p1", "", None, 3500)])]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    lines = adapter.player_props(Book.PAF, FOOTBALL_GAME, football_market_for_label)
    assert lines[0].line == 1.5


def test_football_player_props_ladder_market_shifts_integer_outcome_line() -> None:
    """En explicit ladder-marknad ("Player Shots On Target", linjer 0,5/1,5/2,5
    satta direkt på outcome:et) ska fortfarande fungera - och om Kambi råkar
    skicka en heltalslinje tolkas den som "minst N" (fotbollens konvention)."""
    fixture = {"betOffers": [_offer("Player's shots on target", [
        _outcome("A", "p1", "OT_OVER", 1000, 2500),  # "minst 1" -> över 0,5
    ])]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    lines = adapter.player_props(Book.PAF, FOOTBALL_GAME, football_market_for_label)
    assert lines[0].line == 0.5


def test_football_player_props_zero_or_negative_price_is_ignored() -> None:
    fixture = {"betOffers": [_offer("To score", [_outcome("A", "p1", "", None, 1000)])]}  # odds == 1.0
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    assert adapter.player_props(Book.PAF, FOOTBALL_GAME, football_market_for_label) == []


def test_nba_player_props_rejects_team_handicap_outcomes_without_over_under_label() -> None:
    """Bugg hittad i riktig shadow-körning 28/11: en matchs laghandicap-marknad
    (två lag som utfall, ingen over/under-etikett) föll igenom som "over" och
    laget blev tolkat som spelare ("Richmond Spiders" m.fl.). Den typen av
    outcome saknar en fixed_line (NBA-markets ger alltid fixed_line=None), så
    den ska nu avvisas helt istället för att anta "over"."""
    fixture = {"betOffers": [_offer("Points", [
        _outcome("Richmond Spiders", "team1", "OT_ONE", -14500, 1900),
        _outcome("Virginia Military Institute Keydets", "team2", "OT_TWO", 14500, 1900),
    ])]}
    adapter = KambiAdapter(fetch=lambda u, p: fixture)
    assert adapter.player_props(Book.PAF, NBA_GAME, nba_market_for_label, integer_line_policy="skip") == []


def test_games_uses_nba_specific_path_not_generic_basketball() -> None:
    """Bugg hittad i riktig shadow-körning 28/11: "basketball/all" gav även
    NCAA-collegematcher. Måste vara "basketball/nba" (propsbot/nba.py:76)."""
    seen = {}

    def fetch(url, params):
        seen["url"] = url
        return {"events": []}

    KambiAdapter(fetch=fetch).games(Book.PAF, Sport.NBA, hours_ahead=24)
    assert "/listView/basketball/nba/all/all/matches.json" in seen["url"]


def test_games_football_path_matches_confirmed_production_url() -> None:
    seen = {}

    def fetch(url, params):
        seen["url"] = url
        return {"events": []}

    KambiAdapter(fetch=fetch).games(Book.PAF, Sport.FOOTBALL, hours_ahead=24)
    assert "/listView/football/all/all/all/matches.json" in seen["url"]
