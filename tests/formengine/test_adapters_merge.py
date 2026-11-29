import time

from formengine.adapters.merge import merge_prop_lines
from formengine.schema import Book, Game, Odds, PropLine, Sport, Team

GAME = Game(id="g1", sport=Sport.NBA, start_ts=time.time() + 3600,
            home=Team(id="h", name="H"), away=Team(id="a", name="A"))


def _line(book: Book, price: float) -> PropLine:
    return PropLine(id=f"x:{book.value}", game=GAME, market="points", line=20.5, side="over",
                     player_id="p1", odds=(Odds(book=book, price=price, fetched_ts=time.time()),))


def test_merge_combines_odds_for_same_leg_across_books() -> None:
    merged = merge_prop_lines([_line(Book.PAF, 1.9), _line(Book.ATG, 2.0)])
    assert len(merged) == 1
    assert {o.book for o in merged[0].odds} == {Book.PAF, Book.ATG}
    assert merged[0].best_odds().price == 2.0


def test_merge_keeps_different_legs_separate() -> None:
    other = PropLine(id="y", game=GAME, market="points", line=20.5, side="under",
                      player_id="p1", odds=(Odds(book=Book.PAF, price=1.9, fetched_ts=time.time()),))
    merged = merge_prop_lines([_line(Book.PAF, 1.9), other])
    assert len(merged) == 2
