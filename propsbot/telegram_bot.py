"""Telegram från BettMoto (14/12): "Ta spelet"-knapp, dagssammanfattning och hälsolarm.

Ta spelet: varje A/B-notis får en knapp med callback_data "tog:<kort-id>" (kort-id = de första 10 tecknen
av sha1(tiers-identiteten), Telegram tillåter högst 64 byte). Boten läser knapptrycken med getUpdates
(polling, ingen webhook) vid varje körning och gör om dem till samma meddelanden som webbsidans
"Jag tog spelet" – mina.apply_messages bokför dem i mina_spel.json på botens odds och units.
Bekräftelsen har en "Ångra"-knapp ("angra:<kort-id>").

Bara knapptryck från bottens egna chattar (telegram_chats) räknas. Läget (offset, skickad sammanfattning,
senaste larm) sparas i telegram_state.json på data-grenen.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

TG = "https://api.telegram.org"
STATE = "telegram_state.json"
ALERT_EVERY_S = 6 * 3600          # samma larm högst var 6:e timme (som BettMoto)


def short_id(ident: str) -> str:
    return hashlib.sha1(ident.encode("utf-8")).hexdigest()[:10]


def take_button(ident: str) -> dict:
    return {"text": "✅ Ta spelet", "callback_data": f"tog:{short_id(ident)}"}


def undo_button(ident: str) -> dict:
    return {"text": "↩️ Ångra", "callback_data": f"angra:{short_id(ident)}"}


# ------------------------------------------------------------------ läge
def load_state(root: Path) -> dict:
    try:
        return json.loads((root / STATE).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_state(root: Path, st: dict) -> None:
    """Atomärt (15/12): en halvskriven fil får aldrig läsas som {} och radera övriga nycklar."""
    tmp = root / (STATE + ".tmp")
    tmp.write_text(json.dumps(st, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, root / STATE)


# ------------------------------------------------------------------ Telegram-API
def _api(method: str, body: dict, token: str | None = None, timeout: int = 15) -> dict | None:
    token = token or os.environ.get("TELEGRAM_TOKEN")
    if not token:
        return None
    req = urllib.request.Request(f"{TG}/bot{token}/{method}", data=json.dumps(body).encode("utf-8"), method="POST",
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        # 409 = en webhook är satt eller en annan process läser samma bot – polling går då inte
        print(f"  (Telegram {method}: HTTP {e.code})", flush=True)
    except Exception as e:  # noqa: BLE001 – Telegram får aldrig stoppa skanningen
        print(f"  (Telegram {method}: {type(e).__name__})", flush=True)
    return None


def get_updates(offset: int | None, api=_api) -> list[dict]:
    body = {"timeout": 0, "allowed_updates": ["callback_query"]}
    if offset is not None:
        body["offset"] = offset
    r = api("getUpdates", body)
    return (r or {}).get("result") or [] if (r or {}).get("ok") else []


# ------------------------------------------------------------------ knapptryck -> meddelanden
def updates_to_messages(updates: list[dict], tiers_by_ident: dict, chat_ids: set) -> tuple[list[dict], list[dict]]:
    """(meddelanden i ntfy-format för mina.apply_messages, kvitton att svara på).
    Kvitto: {"cq_id", "chat_id", "typ", "ident", "text"}. Okända/främmande tryck kvitteras utan bokföring."""
    by_short = {short_id(i): i for i in tiers_by_ident}
    msgs, acks = [], []
    allowed = {str(c) for c in chat_ids if c}
    for u in updates:
        cq = u.get("callback_query") or {}
        if not cq:
            continue
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id")
        data = cq.get("data") or ""
        typ, _, sid = data.partition(":")
        ack = {"cq_id": cq.get("id"), "chat_id": chat, "typ": typ, "ident": None, "text": ""}
        if str(chat) not in allowed:
            ack["text"] = "Okänd chatt – inget bokfört."
            acks.append(ack)
            continue
        ident = by_short.get(sid)
        if typ not in ("tog", "angra") or not ident:
            ack["text"] = "Spelet finns inte längre – inget bokfört."
            acks.append(ack)
            continue
        tb = tiers_by_ident[ident]
        try:
            ko = float(tb.get("avspark") or 0)
            odds, units = float(tb.get("odds")), float(tb.get("units"))
        except (TypeError, ValueError):
            ko, odds, units = 0.0, 0.0, 0.0
        if typ == "tog" and ko and ko < time.time():
            ack["text"] = "Matchen har startat – inget bokfört."
            acks.append(ack)
            continue
        if typ == "tog" and not (1.01 <= odds <= 100 and 0 < units <= 20):     # samma gränser som mina.apply_messages
            ack["text"] = "Odds/insats saknas för spelet – bokför det på sidan."
            acks.append(ack)
            continue
        x = {"v": 1, "typ": typ, "ident": ident, "sport": tb.get("sport"), "odds": odds or None,
             "units": units or None, "bolag": tb.get("bolag"), "ts": time.time()}    # ts = när du tryckte
        msgs.append({"id": f"tg{u.get('update_id')}", "time": time.time(), "event": "message", "message": json.dumps(x)})
        ack.update(ident=ident)
        acks.append(ack)
    return msgs, acks


# Lästa men ännu inte kvitterade knapptryck: kvitteras (offset + svar) först när Mina spel är sparat,
# så att ett avbrott mellan läsning och bokföring aldrig tappar ett tryck (dubbletter stoppas av book.seen).
PENDING: dict = {}


def poll_taken(root: Path, settings: dict, tiers_by_ident: dict, log=print, api=_api) -> list[dict]:
    """Läser knapptrycken sedan förra körningen. Returnerar meddelanden till mina.apply_messages.
    Anropa confirm_taken() efter att bokföringen sparats."""
    PENDING.clear()
    if not settings.get("telegram_take_button", True) or (api is _api and not os.environ.get("TELEGRAM_TOKEN")):
        return []
    ups = get_updates(load_state(root).get("offset"), api=api)
    if not ups:
        return []
    chats = set((settings.get("telegram_chats") or {}).values())
    msgs, acks = updates_to_messages(ups, tiers_by_ident, chats)
    PENDING.update(offset=max(u.get("update_id", 0) for u in ups) + 1, acks=acks, api=api)
    log(f"Telegram: {len(ups)} knapptryck, {len(msgs)} att bokföra")
    return msgs


def confirm_taken(root: Path, booked: dict, tiers_by_ident: dict) -> int:
    """Efter book.save(): flytta offset och svara på trycken utifrån vad som faktiskt står i Mina spel."""
    if not PENDING:
        return 0
    api = PENDING["api"]
    st = load_state(root)
    st["offset"] = PENDING["offset"]
    save_state(root, st)
    for a in PENDING["acks"]:
        if a["ident"]:
            ok = (a["ident"] in booked) if a["typ"] == "tog" else (a["ident"] not in booked)
            a["text"] = ("Bokfört ✅" if a["typ"] == "tog" else "Ångrat ↩️") if ok else "Kunde inte bokföras – använd sidan."
        else:
            ok = False
        api("answerCallbackQuery", {"callback_query_id": a["cq_id"], "text": a["text"]})
        if ok and a["chat_id"]:
            tb = tiers_by_ident[a["ident"]]
            what = tb.get("spel_text") or tb.get("marknad")
            who = tb.get("spelare") or tb.get("match")
            body = {"chat_id": a["chat_id"], "disable_notification": True,
                    "text": (f"{a['text']} {who} – {what} @ {tb.get('odds')} ({tb.get('units')}u)" if a["typ"] == "tog"
                             else f"{a['text']} {who} – {what}")}
            if a["typ"] == "tog":
                body["reply_markup"] = {"inline_keyboard": [[undo_button(a["ident"])]]}
            api("sendMessage", body)
    n = len(PENDING["acks"])
    PENDING.clear()
    return n


# ------------------------------------------------------------------ dagssammanfattning
def _local(ts: float) -> datetime:
    try:
        from zoneinfo import ZoneInfo
        return datetime.fromtimestamp(ts, ZoneInfo("Europe/Stockholm"))
    except Exception:  # noqa: BLE001 – saknas tidszonsdata: vintertid
        return datetime.fromtimestamp(ts, timezone(timedelta(hours=1)))


def summary_text(mina: list[dict], now: float) -> str:
    """Gårdagens avgjorda (dina tagna spel, efter avspark), öppna spel och totalen hittills."""
    today = _local(now).date()
    yday = today - timedelta(days=1)
    done = [b for b in mina if b.get("status") in ("vunnen", "förlorad", "push", "struken") and b.get("resultat_u") is not None]
    y = [b for b in done if b.get("avspark") and _local(b["avspark"]).date() == yday]
    opn = [b for b in mina if b.get("status") == "öppen"]

    def line(bs):
        n = len(bs)
        res = sum(b["resultat_u"] for b in bs)
        st = sum(b.get("units") or 0 for b in bs if b.get("status") != "struken")
        w = sum(b.get("status") == "vunnen" for b in bs)
        clv = [b["clv_pp"] for b in bs if b.get("clv_pp") is not None]
        roi = f", ROI {100 * res / st:+.1f} %" if st else ""
        c = f", CLV {sum(clv) / len(clv):+.2f} pe" if clv else ""
        return f"{n} spel, {w} vunna, {res:+.2f}u{roi}{c}"
    out = [f"☀️ Propsbot {today:%d/%m}"]
    out.append(f"Igår: {line(y)}" if y else "Igår: inga avgjorda spel")
    out.append(f"Totalt: {line(done)}" if done else "Totalt: inga avgjorda spel än")
    out.append(f"Öppna spel: {len(opn)}")
    return "\n".join(out)


def daily_summary(root: Path, settings: dict, now: float | None = None, log=print, api=_api) -> bool:
    """En gång per dag, första körningen efter telegram_summary_hour (svensk tid)."""
    now = now or time.time()
    hour = settings.get("telegram_summary_hour", 8)
    chat = (settings.get("telegram_chats") or {}).get("main")
    loc = _local(now)
    st = load_state(root)
    if hour is None or not chat or loc.hour < hour or st.get("summary_date") == loc.date().isoformat():
        return False
    try:
        mina = list(json.loads((root / "mina_spel.json").read_text(encoding="utf-8")).get("spel", {}).values())
    except (FileNotFoundError, json.JSONDecodeError, AttributeError):
        mina = []
    r = api("sendMessage", {"chat_id": chat, "text": summary_text(mina, now), "disable_notification": True})
    if r and r.get("ok"):
        st["summary_date"] = loc.date().isoformat()
        save_state(root, st)
        log("Telegram: dagssammanfattning skickad")
        return True
    return False


# ------------------------------------------------------------------ hälsolarm
def alert(root: Path, settings: dict, key: str, text: str, now: float | None = None, api=_api) -> bool:
    """Systemfel till huvudchatten, samma nyckel högst var 6:e timme."""
    now = now or time.time()
    chat = (settings.get("telegram_chats") or {}).get("main")
    if not chat or not settings.get("telegram_health", True):
        return False
    st = load_state(root)
    last = (st.get("alerts") or {}).get(key)
    if last is not None and now - last < ALERT_EVERY_S:
        return False
    r = api("sendMessage", {"chat_id": chat, "text": f"⚠️ Propsbot: {text}"[:4000]})
    if r and r.get("ok"):
        st.setdefault("alerts", {})[key] = now
        save_state(root, st)
        return True
    return False


OUTAGE_MIN_S = 30 * 60      # 15/12: larma först när källan varit nere minst 30 min ...
OUTAGE_MIN_SCANS = 3        # ... och i minst 3 skanningar i rad (enstaka fel larmar aldrig)


def source_status(root: Path, settings: dict, source: str, ok: bool, detail: str = "",
                  now: float | None = None, api=_api) -> str | None:
    """Avbrottslarm per källa (15/12, Pinnacle låg nere 14/12 12–16 UTC utan larm).
    Ett larm per avbrott när källan varit nere i OUTAGE_MIN_S och OUTAGE_MIN_SCANS skanningar,
    och ett tyst besked när den svarar igen. Returnerar "larm", "tillbaka" eller None."""
    now = now or time.time()
    st = load_state(root)
    if ok and source not in (st.get("avbrott") or {}):
        return None                                      # normalläget: inget att spara
    o = (st.setdefault("avbrott", {})).get(source) or {}
    chat = (settings.get("telegram_chats") or {}).get("main")
    on = bool(chat) and settings.get("telegram_health", True)
    out = None
    if ok:
        if o.get("larmat") and on:
            mins = round((now - o["sedan"]) / 60)
            r = api("sendMessage", {"chat_id": chat, "disable_notification": True,
                                    "text": f"✅ Propsbot: {source} svarar igen efter cirka {mins} min."})
            if r and r.get("ok"):
                out = "tillbaka"
        o = None
    else:
        o = {"sedan": o.get("sedan", now), "n": o.get("n", 0) + 1, "larmat": o.get("larmat", False),
             "fel": detail[:200]}
        if on and not o["larmat"] and o["n"] >= OUTAGE_MIN_SCANS and now - o["sedan"] >= OUTAGE_MIN_S:
            since = _local(o["sedan"]).strftime("%H:%M")
            r = api("sendMessage", {"chat_id": chat, "text":
                    f"⚠️ Propsbot: {source} svarar inte sedan {since} ({o['n']} skanningar i rad). "
                    f"Spel som jämförs mot {source} hittas inte under tiden. Senaste fel: {detail[:150]}"})
            if r and r.get("ok"):
                o["larmat"] = True
                out = "larm"
    st = load_state(root)                                # läs om efter nätverksanropet: rör bara vår nyckel
    if o is None:
        (st.get("avbrott") or {}).pop(source, None)
    else:
        st.setdefault("avbrott", {})[source] = o
    save_state(root, st)
    return out
