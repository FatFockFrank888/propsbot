import time

import pytest

from formengine.adapters.http import FetchError
from formengine.adapters.kambi import OFFERING_BY_BOOK, KambiAdapter
from formengine.schema import Book, Sport


def _event(event_id: int, start_iso: str, state: str | None = "NOT_STARTED") -> dict:
    return {
        "event": {
            "id": event_id,
            "homeName": f"Home{event_id}",
            "awayName": f"Away{event_id}",
            "start": start_iso,
            "group": "Allsvenskan",
            "state": state,
        }
    }


def test_games_filters_to_window_and_not_started() -> None:
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    far = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 100 * 3600))
    started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 1800))

    fixture = {"events": [
        _event(1, soon),
        _event(2, far),
        _event(3, started, state="STARTED"),
        _event(4, soon, state=None),
    ]}

    calls: list[str] = []

    def fetch(url, params):
        calls.append(url)
        return fixture

    adapter = KambiAdapter(fetch=fetch)
    games = adapter.games(Book.PAF, Sport.FOOTBALL, hours_ahead=24, now=now)

    ids = {g.id for g in games}
    assert ids == {"1", "4"}
    assert all(f"/{OFFERING_BY_BOOK[Book.PAF]}/" in url for url in calls)
    assert any("listView/football/" in url for url in calls)


def test_games_maps_book_to_correct_offering_code() -> None:
    seen = {}

    def fetch(url, params):
        seen["url"] = url
        return {"events": []}

    for book, offering in OFFERING_BY_BOOK.items():
        KambiAdapter(fetch=fetch).games(book, Sport.FOOTBALL, hours_ahead=1)
        assert f"/{offering}/" in seen["url"]


def test_games_falls_back_to_second_base_when_first_fails() -> None:
    now = time.time()
    soon = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 3600))
    fixture = {"events": [_event(1, soon)]}
    attempted: list[str] = []

    def fetch(url, params):
        attempted.append(url)
        if "eu-offering-api" in url:
            raise FetchError("boom")
        return fixture

    games = KambiAdapter(fetch=fetch).games(Book.ATG, Sport.FOOTBALL, hours_ahead=24, now=now)

    assert len(games) == 1
    assert any("eu-offering-api" in u for u in attempted)
    assert any("eu-offering.kambicdn.org" in u for u in attempted)


def test_games_raises_when_every_base_fails() -> None:
    def fetch(url, params):
        raise FetchError("down")

    with pytest.raises(FetchError):
        KambiAdapter(fetch=fetch).games(Book.SVENSKA_SPEL, Sport.FOOTBALL, hours_ahead=24)


def test_games_returns_empty_list_when_no_data() -> None:
    def fetch(url, params):
        return None

    assert KambiAdapter(fetch=fetch).games(Book.PAF, Sport.NBA, hours_ahead=24) == []


def test_games_skips_malformed_start_timestamp() -> None:
    fixture = {"events": [_event(1, "not-a-date")]}

    def fetch(url, params):
        return fixture

    assert KambiAdapter(fetch=fetch).games(Book.PAF, Sport.HOCKEY, hours_ahead=24) == []
