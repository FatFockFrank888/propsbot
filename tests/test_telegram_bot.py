"""Telegram från BettMoto (14/12): knappar, polling, sammanfattning, larm – helt torrt (falskt API)."""
import json
import time

from propsbot import mina, telegram_bot as tg

FUT = time.time() + 3600
TIERS = {"fotboll|k1|1x2|0|home": {"ident": "fotboll|k1|1x2|0|home", "sport": "fotboll", "odds": 2.1, "units": 2,
                                   "bolag": "paf", "avspark": FUT, "match": "A – B", "spelare": "A", "spel_text": "1X2: 1",
                                   "kalla_fil": "sides_spel.json", "kalla_key": "k1|1x2|0|home|paf"}}
IDENT = "fotboll|k1|1x2|0|home"
S = {"telegram_chats": {"main": 111, "tier": 222}, "telegram_take_button": True, "telegram_summary_hour": 8}


class FakeApi:
    def __init__(self, updates=None):
        self.calls, self.updates = [], updates or []

    def __call__(self, method, body, *a, **k):
        self.calls.append((method, body))
        if method == "getUpdates":
            return {"ok": True, "result": self.updates}
        return {"ok": True}


def _cq(uid, data, chat=222):
    return {"update_id": uid, "callback_query": {"id": f"c{uid}", "data": data,
                                                  "message": {"chat": {"id": chat}, "date": 1}}}


def test_button_fits_telegram_limit():
    b = tg.take_button("nba|" + "x" * 200)
    assert len(b["callback_data"].encode()) <= 64


def test_take_and_undo_book_in_mina(tmp_path):
    api = FakeApi([_cq(5, "tog:" + tg.short_id(IDENT))])
    msgs = tg.poll_taken(tmp_path, S, TIERS, log=lambda *_: None, api=api)
    assert "offset" not in tg.load_state(tmp_path)            # inget kvitteras före bokföringen
    book = mina.Book(tmp_path / "mina_spel.json")
    assert mina.apply_messages(book, msgs, TIERS, time.time()) == 1
    assert book.bets[IDENT]["odds"] == 2.1 and book.bets[IDENT]["units"] == 2
    tg.confirm_taken(tmp_path, book.bets, TIERS)
    assert tg.load_state(tmp_path)["offset"] == 6
    sent = [b for m, b in api.calls if m == "sendMessage"]
    assert sent and "angra:" in json.dumps(sent[0]["reply_markup"])
    api2 = FakeApi([_cq(6, "angra:" + tg.short_id(IDENT))])
    msgs = tg.poll_taken(tmp_path, S, TIERS, log=lambda *_: None, api=api2)
    assert ("getUpdates", {"timeout": 0, "allowed_updates": ["callback_query"], "offset": 6}) in api2.calls
    mina.apply_messages(book, msgs, TIERS, time.time())
    tg.confirm_taken(tmp_path, book.bets, TIERS)
    assert IDENT not in book.bets
    assert any(m == "answerCallbackQuery" and b["text"].startswith("Ångrat") for m, b in api2.calls)


def test_bad_odds_not_confirmed_as_booked(tmp_path):
    t = {IDENT: dict(TIERS[IDENT], units=None)}
    api = FakeApi([_cq(1, "tog:" + tg.short_id(IDENT))])
    assert tg.poll_taken(tmp_path, S, t, log=lambda *_: None, api=api) == []
    tg.confirm_taken(tmp_path, {}, t)
    texts = [b["text"] for m, b in api.calls if m == "answerCallbackQuery"]
    assert texts and "Bokfört" not in texts[0] and not [1 for m, _ in api.calls if m == "sendMessage"]


def test_foreign_chat_and_unknown_bet_not_booked(tmp_path):
    api = FakeApi([_cq(1, "tog:" + tg.short_id(IDENT), chat=999), _cq(2, "tog:deadbeef00")])
    msgs = tg.poll_taken(tmp_path, S, TIERS, log=lambda *_: None, api=api)
    assert msgs == []
    tg.confirm_taken(tmp_path, {}, TIERS)
    assert len([1 for m, _ in api.calls if m == "answerCallbackQuery"]) == 2


def test_started_match_not_booked(tmp_path):
    t = {IDENT: dict(TIERS[IDENT], avspark=time.time() - 60)}
    msgs = tg.poll_taken(tmp_path, S, t, log=lambda *_: None, api=FakeApi([_cq(1, "tog:" + tg.short_id(IDENT))]))
    assert msgs == []


def test_daily_summary_once_after_hour(tmp_path):
    from datetime import datetime
    from zoneinfo import ZoneInfo
    z = ZoneInfo("Europe/Stockholm")
    morning = datetime(2026, 12, 15, 7, 30, tzinfo=z).timestamp()
    later = datetime(2026, 12, 15, 8, 5, tzinfo=z).timestamp()
    yday = datetime(2026, 12, 14, 20, 0, tzinfo=z).timestamp()
    (tmp_path / "mina_spel.json").write_text(json.dumps({"spel": {
        "a": {"status": "vunnen", "resultat_u": 1.1, "units": 1, "avspark": yday, "clv_pp": 2.0},
        "b": {"status": "förlorad", "resultat_u": -1.0, "units": 1, "avspark": yday},
        "c": {"status": "öppen", "units": 1, "avspark": later + 3600}}}), encoding="utf-8")
    api = FakeApi()
    assert not tg.daily_summary(tmp_path, S, morning, log=lambda *_: None, api=api)
    assert tg.daily_summary(tmp_path, S, later, log=lambda *_: None, api=api)
    assert not tg.daily_summary(tmp_path, S, later + 600, log=lambda *_: None, api=api)
    text = [b for m, b in api.calls if m == "sendMessage"][0]["text"]
    assert "Igår: 2 spel, 1 vunna, +0.10u" in text and "Öppna spel: 1" in text and [b for m, b in api.calls][0]["chat_id"] == 111


def test_alert_throttled(tmp_path):
    api = FakeApi()
    assert tg.alert(tmp_path, S, "nba", "kraschade", now=1000, api=api)
    assert not tg.alert(tmp_path, S, "nba", "kraschade", now=1000 + 3600, api=api)
    assert tg.alert(tmp_path, S, "fotboll", "kraschade", now=1000 + 3600, api=api)
    assert tg.alert(tmp_path, S, "nba", "kraschade", now=1000 + 7 * 3600, api=api)


def test_no_token_no_network(tmp_path, monkeypatch):
    monkeypatch.delenv("TELEGRAM_TOKEN", raising=False)
    assert tg.poll_taken(tmp_path, S, TIERS, log=lambda *_: None) == []
