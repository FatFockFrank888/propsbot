import time

from formengine.adapters.match_resolve import resolve_espn_team_ids, same_match, team_key
from formengine.schema import Game, Sport, Team


def _game(home, away, start, home_id="h", away_id="a") -> Game:
    return Game(id="x", sport=Sport.NBA, start_ts=start,
                home=Team(id=home_id, name=home), away=Team(id=away_id, name=away))


def test_team_key_strips_common_suffixes() -> None:
    assert team_key("Arsenal FC") == team_key("Arsenal")


def test_same_match_true_for_similar_names_and_close_time() -> None:
    now = time.time()
    a = _game("Los Angeles Lakers", "Boston Celtics", now)
    b = _game("LA Lakers", "Boston Celtics", now + 600)
    assert same_match(a.home.name, a.away.name, a.start_ts, b.home.name, b.away.name, b.start_ts)


def test_same_match_false_for_different_time() -> None:
    now = time.time()
    a = _game("Lakers", "Celtics", now)
    b = _game("Lakers", "Celtics", now + 5 * 3600)
    assert not same_match(a.home.name, a.away.name, a.start_ts, b.home.name, b.away.name, b.start_ts)


def test_same_match_false_for_different_teams() -> None:
    now = time.time()
    a = _game("Lakers", "Celtics", now)
    b = _game("Warriors", "Nets", now)
    assert not same_match(a.home.name, a.away.name, a.start_ts, b.home.name, b.away.name, b.start_ts)


def test_resolve_espn_team_ids_finds_matching_espn_game() -> None:
    now = time.time()
    kambi_game = _game("Los Angeles Lakers", "Boston Celtics", now, home_id="k:home", away_id="k:away")
    espn_games = [
        _game("Golden State Warriors", "Brooklyn Nets", now, home_id="9", away_id="17"),
        _game("LA Lakers", "Boston Celtics", now + 300, home_id="13", away_id="2"),
    ]
    assert resolve_espn_team_ids(kambi_game, espn_games) == ("13", "2")


def test_resolve_espn_team_ids_returns_none_when_no_match() -> None:
    now = time.time()
    kambi_game = _game("Los Angeles Lakers", "Boston Celtics", now)
    espn_games = [_game("Golden State Warriors", "Brooklyn Nets", now)]
    assert resolve_espn_team_ids(kambi_game, espn_games) is None
