"""Tennis i skuggläge (15/12): matchvinnare hos Kambi-bolagen mot Pinnacle utan marginal.

Bara bokföring – inga notiser, inga insatser, ingår inte i A/B/C Tier. Syftet är bevis: går
Kambis tennispriser att slå mot Pinnacles stängning (CLV) och ger det plus över tid (ROI)?
Tennis går live först efter bevisregeln (positiv CLV och ROI på minst ~150 avgjorda), och det
beslutet tas av en människa.

Flöde per skanning:
  1. Kambi (spelbara bolag): listView/tennis med "Match Odds" direkt i listan.
  2. Pinnacle (sport 33): ligor -> matcher -> moneyline, utan marginal (proportionell devig).
  3. Para ihop på spelarnamn (båda ordningarna) och starttid (±3 h).
  4. Bästa Kambi-odds per spelare -> edge mot Pinnacle. Ett skuggspel per match (störst edge).
  5. Stängning: senaste Kambi-odds och Pinnacles sannolikhet före start.
  6. Rättning: ESPN:s tennisresultat (bara ATP/WTA-touren täcks). Uppgivet/walkover = struken.

BettMotos tennismodell flyttades inte: den förlorade mot Pinnacles stängning (BettMoto tennis.md §26)
och dess spelardata (Sackmann) slutade uppdateras 25/5 2026.
"""
from __future__ import annotations

import json
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

from .ledger import Ledger, rensa_nan

PIN_TENNIS = 33
FILE = "tennis_skugga.json"

DEFAULTS = {
    "tennis_on": True,
    "tennis_hours_ahead": 24,
    "tennis_shadow_min_edge": 0.02,
    "tennis_max_edge": 0.15,
    "tennis_odds_window": [1.30, 6.00],
    "tennis_tours": ["ATP", "WTA"],
    "tennis_exclude": ["challenger", "itf", "utr", "qual", "doubles", "dubbel", "exhibition", "125"],
}


def cfg(settings: dict) -> dict:
    return {k: settings.get(k, v) for k, v in DEFAULTS.items()}


# ------------------------------------------------------------------ namn
def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return " ".join("".join(ch if ch.isalnum() else " " for ch in s).split())


def same_player(a: str, b: str) -> bool:
    """Samma spelare: samma ord i valfri ordning ('Yanan Hou' = 'Hou Yanan'), eller samma efternamn
    och förnamnsinitial ('C. Alcaraz' = 'Carlos Alcaraz')."""
    ta, tb = _norm(a).split(), _norm(b).split()
    if not ta or not tb:
        return False
    if sorted(ta) == sorted(tb):
        return True
    return ta[-1] == tb[-1] and ta[0][:1] == tb[0][:1]


def _wanted(path: str, c: dict) -> bool:
    p = path.lower()
    return any(t.lower() in p for t in c["tennis_tours"]) and not any(x in p for x in c["tennis_exclude"])


def _ts(s: str) -> float:
    if not isinstance(s, str):
        raise ValueError("saknar tid")
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


# ------------------------------------------------------------------ källor
def kambi_matches(raw: dict | None, book: str, now: float, c: dict) -> list[dict]:
    """Matcher med Match Odds ur Kambis listView/tennis (singel, rätt tour, ej startade, inom fönstret)."""
    out = []
    for it in (raw or {}).get("events", []):
        ev = it.get("event", {})
        if ev.get("state") not in (None, "NOT_STARTED"):
            continue
        try:
            start = _ts(ev["start"])
        except (KeyError, ValueError):
            continue
        if not (now < start <= now + c["tennis_hours_ahead"] * 3600):
            continue
        path = " / ".join(p.get("englishName", p.get("name", "")) for p in ev.get("path", []))
        if not _wanted(path, c) or "/" in (ev.get("homeName") or "") + (ev.get("awayName") or ""):
            continue
        odds = {}
        for bo in it.get("betOffers", []):
            if (bo.get("criterion", {}).get("englishLabel") or "").lower() != "match odds":
                continue
            for o in bo.get("outcomes", []):
                if o.get("status", "OPEN") == "OPEN" and o.get("odds") and o.get("type") in ("OT_ONE", "OT_TWO"):
                    odds[1 if o["type"] == "OT_ONE" else 2] = o["odds"] / 1000.0
        if 1 in odds and 2 in odds:
            out.append({"book": book, "event_id": ev.get("id"), "p1": ev.get("homeName"), "p2": ev.get("awayName"),
                        "start": start, "league": path, "odds": (odds[1], odds[2])})
    return out


def _american(p: float) -> float:
    return 1 + p / 100.0 if p > 0 else 1 + 100.0 / abs(p)


def pin_matches(leagues: list[dict], matchups_by_league: dict, markets_by_league: dict, now: float,
                c: dict) -> list[dict]:
    """Pinnacles moneyline (hela matchen) utan marginal per match."""
    out = []
    for lg in leagues:
        if not _wanted(lg.get("name", ""), c):
            continue
        mus = {m["id"]: m for m in matchups_by_league.get(lg["id"], []) or []
               if m.get("type") == "matchup" and not m.get("parent")}
        for mk in markets_by_league.get(lg["id"], []) or []:
            if mk.get("type") != "moneyline" or mk.get("period") != 0 or mk.get("status", "open") != "open":
                continue
            m = mus.get(mk.get("matchupId"))
            if not m:
                continue
            try:
                start = _ts(m["startTime"])
            except (KeyError, ValueError):
                continue
            if not (now < start <= now + c["tennis_hours_ahead"] * 3600 + 3 * 3600):
                continue
            names = {p.get("alignment"): p.get("name") for p in m.get("participants", [])}
            pr = {x.get("designation"): x.get("price") for x in mk.get("prices", [])}
            if not (names.get("home") and names.get("away") and pr.get("home") and pr.get("away")):
                continue
            if "/" in names["home"] + names["away"]:
                continue
            o1, o2 = _american(pr["home"]), _american(pr["away"])
            s = 1 / o1 + 1 / o2
            out.append({"id": m["id"], "p1": names["home"], "p2": names["away"], "start": start,
                        "league": lg.get("name", ""), "p": (1 / o1 / s, 1 / o2 / s), "limit": mk.get("limits")})
    return out


def pair(k: dict, pins: list[dict]) -> tuple[dict, bool] | None:
    """Pinnacle-matchen för en Kambi-match, och om spelarna står i omvänd ordning."""
    for p in pins:
        if abs(p["start"] - k["start"]) > 3 * 3600:
            continue
        if same_player(k["p1"], p["p1"]) and same_player(k["p2"], p["p2"]):
            return p, False
        if same_player(k["p1"], p["p2"]) and same_player(k["p2"], p["p1"]):
            return p, True
    return None


# ------------------------------------------------------------------ utvärdering och bokföring
def evaluate(kms: list[dict], pins: list[dict], c: dict) -> tuple[list[dict], int]:
    """Bästa Kambi-odds per match och spelare mot Pinnacle. Returnerar (kandidater, antal ej ihopparade)."""
    by_match: dict = {}
    unpaired = 0
    for k in kms:
        hit = pair(k, pins)
        if not hit:
            unpaired += 1
            continue
        p, flip = hit
        pp = (p["p"][1], p["p"][0]) if flip else p["p"]
        for side, odds, prob, who in ((1, k["odds"][0], pp[0], k["p1"]), (2, k["odds"][1], pp[1], k["p2"])):
            pin_side = (3 - side) if flip else side          # spelarens sida hos Pinnacle (samma för alla bolag)
            key = (p["id"], pin_side)
            cur = by_match.get(key)
            if cur is None or odds > cur["odds"]:
                by_match[key] = {"pin_id": p["id"], "side": side, "pin_side": pin_side, "spelare": who, "odds": odds,
                                 "p": prob, "edge": prob * odds - 1, "book": k["book"], "k": k, "pin": p, "flip": flip}
    lo, hi = c["tennis_odds_window"]
    out = [x for x in by_match.values() if lo <= x["odds"] <= hi]
    return out, unpaired


def _bet(x: dict, now: float) -> dict:
    k = x["k"]
    mid = f"tennis{x['pin_id']}"
    side = "home" if x["side"] == 1 else "away"
    return {"key": f"{mid}|ml|0|{side}|{x['book']}", "id": 0, "bokford": now, "sport": "tennis",
            "match_id": mid, "match": f"{k['p1']} – {k['p2']}", "hemma": k["p1"], "borta": k["p2"],
            "liga": k["league"], "avspark": k["start"], "spelare": x["spelare"], "spelare_id": "match",
            "marknad": "ml", "linje": 0, "sida": side, "spel_text": f"Vinnare: {x['spelare']}",
            "bolag": x["book"], "odds": x["odds"], "sannolikhet": x["p"], "ratt_odds": 1 / x["p"],
            "edge": x["edge"], "insats_pct": 0.01, "stangning": x["odds"], "pin_p": x["p"], "pin_stang_p": x["p"],
            "pin_grans": x["pin"].get("limit"), "pin_sida": x["pin_side"], "status": "öppen", "stopp": "skuggläge (tennis)",
            "utfall": None, "resultat_enheter": None}


def record(lg: Ledger, cands: list[dict], c: dict, now: float) -> list[dict]:
    """Ett skuggspel per match: störst edge, inom edgegolv och -tak."""
    best: dict = {}
    for x in cands:
        if c["tennis_shadow_min_edge"] <= x["edge"] <= c["tennis_max_edge"]:
            if x["pin_id"] not in best or x["edge"] > best[x["pin_id"]]["edge"]:
                best[x["pin_id"]] = x
    have = {b["match_id"] for b in lg.bets}
    new = []
    for x in best.values():
        b = _bet(x, now)
        if b["match_id"] in have or b["key"] in lg.by_key:
            continue
        b["id"] = len(lg.bets) + 1
        lg.bets.append(b)
        lg.by_key[b["key"]] = b
        new.append(b)
    return new


def update_closing(lg: Ledger, cands: list[dict], now: float, kms: list[dict] | None = None) -> int:
    """Stängning före start: det spelade bolagets senaste odds för samma spelare (ur alla Kambi-matcher,
    inte bara bästa bolaget) och Pinnacles senaste sannolikhet för samma spelare (nycklad på Pinnacles sida)."""
    latest_p = {(f"tennis{x['pin_id']}", x["pin_side"]): x["p"] for x in cands}
    n = 0
    for b in lg.bets:
        if b["status"] != "öppen" or now >= b["avspark"]:
            continue
        for k in kms or []:
            if k["book"] != b["bolag"] or abs(k["start"] - b["avspark"]) > 3 * 3600:
                continue
            if same_player(k["p1"], b["spelare"]) and same_player(k["p2"], b["borta"] if b["sida"] == "home" else b["hemma"]):
                b["stangning"] = k["odds"][0]
            elif same_player(k["p2"], b["spelare"]) and same_player(k["p1"], b["borta"] if b["sida"] == "home" else b["hemma"]):
                b["stangning"] = k["odds"][1]
        p = latest_p.get((b["match_id"], b.get("pin_sida")))
        if p is not None:
            b["pin_stang_p"] = p
            n += 1
    return n


# ------------------------------------------------------------------ rättning (ESPN)
def espn_results(scoreboards: list[dict]) -> list[dict]:
    """[{"p1", "p2", "start", "winner": 1|2|None, "void": orsak|None}] ur ESPN:s tennis-scoreboards (singel)."""
    out = []
    for d in scoreboards:
        for ev in (d or {}).get("events", []):
            comps = [c for g in ev.get("groupings", []) for c in g.get("competitions", [])] or ev.get("competitions", [])
            for c in comps:
                st = (c.get("status") or {}).get("type") or {}
                if not st.get("completed"):
                    continue
                cps = c.get("competitors", [])
                if len(cps) != 2 or any("athlete" not in x for x in cps):
                    continue                                    # dubbel (roster) hoppas över
                try:
                    start = _ts(c.get("startDate") or c.get("date"))
                except (TypeError, ValueError):
                    continue
                name = (st.get("name") or "").upper()
                detail = (st.get("detail") or "") + " " + " ".join(n.get("text", "") for n in c.get("notes", []) or [])
                void = None
                if name != "STATUS_FINAL" or any(w in " " + detail.lower() for w in ("retired", " ret.", " ret ", "walkover", "w/o")):
                    void = (st.get("description") or name or "ej fullbordad").strip()
                win = 1 if cps[0].get("winner") else 2 if cps[1].get("winner") else None
                out.append({"p1": cps[0]["athlete"].get("displayName", ""), "p2": cps[1]["athlete"].get("displayName", ""),
                            "start": start, "winner": win, "void": void})
    return out


def settle(lg: Ledger, results: list[dict]) -> list[str]:
    log = []
    for b in lg.bets:
        if b["status"] != "öppen":
            continue
        for r in results:
            if abs(r["start"] - b["avspark"]) > 12 * 3600:
                continue
            if same_player(b["hemma"], r["p1"]) and same_player(b["borta"], r["p2"]):
                win_home = r["winner"] == 1
            elif same_player(b["hemma"], r["p2"]) and same_player(b["borta"], r["p1"]):
                win_home = r["winner"] == 2
            else:
                continue
            if r["void"] or r["winner"] is None:
                b.update(status="struken", resultat_enheter=0.0, struken_orsak=r["void"] or "utan vinnare")
                log.append(f"Tennis struken: {b['match']} – {b['struken_orsak']}")
                break
            won = win_home == (b["sida"] == "home")
            st = b["insats_pct"]
            b.update(status="vunnen" if won else "förlorad", utfall="vinst" if won else "förlust",
                     resultat_enheter=(b["odds"] - 1) * st if won else -st)
            log.append(f"Tennis rättad: {b['match']} {b['spel_text']} -> {b['status']}")
            break
    return log


def summary(lg: Ledger) -> dict:
    """ROI (flat), CLV mot Pinnacles stängning och andel som slog stängningen, på avgjorda skuggspel."""
    done = [b for b in lg.counted if b["status"] in ("vunnen", "förlorad")]
    n = len(done)
    roi = sum((b["odds"] - 1) if b["status"] == "vunnen" else -1 for b in done) / n if n else None
    clv = [(b["pin_stang_p"] - 1 / b["odds"]) * 100 for b in done if b.get("pin_stang_p") and b.get("odds")]
    return {"avgjorda": n, "oppna": sum(b["status"] == "öppen" for b in lg.bets),
            "roi": roi, "clv_pp": sum(clv) / len(clv) if clv else None,
            "slog_stangning": sum(x > 0 for x in clv) / len(clv) if clv else None}


# ------------------------------------------------------------------ körning
def run(root: Path, settings: dict, log=print, kambi=None, pinnacle=None, espn_get=None, now: float | None = None) -> dict:
    """En skanning. kambi/pinnacle/espn_get kan bytas ut i tester."""
    c = cfg(settings)
    if not c["tennis_on"]:
        return {}
    now = now or time.time()
    from .sources.http import JsonClient
    if kambi is None or pinnacle is None or espn_get is None:
        client = JsonClient(root / ".cache_odds", ttl_s=240, min_interval_s=0.3)
        if kambi is None:
            from .sources.kambi_public import KambiPublic
            kambi = KambiPublic(client, market=settings.get("kambi_market", "SE"))
        if pinnacle is None:
            from .sources.pinnacle_public import PinnaclePublic
            pinnacle = PinnaclePublic(JsonClient(root / ".cache_odds", ttl_s=240, min_interval_s=0.3))
        if espn_get is None:
            espn_get = lambda url: client.get(url, ttl=1800)   # noqa: E731
    lg = Ledger(root / FILE)
    offerings = settings.get("kambi_offerings", {})
    playable = set(settings.get("playable_books", ["paf", "atg", "svenskaspel"]))
    kms = []
    for off, book in offerings.items():
        if book not in playable:
            continue
        try:
            raw = kambi._get(off, "listView/tennis/all/all/all/matches.json", {"useCombined": "true"})
            kms += kambi_matches(raw, book, now, c)
        except Exception as e:  # noqa: BLE001 – en källa får aldrig stoppa skanningen
            log(f"Tennis: Kambi {book} fel {type(e).__name__}: {e}")
    pins, n_pin_lg, n_pin_all = [], 0, None
    try:
        from .sources.pinnacle_public import BASE
        all_lg = pinnacle.c.get(f"{BASE}/sports/{PIN_TENNIS}/leagues", {"all": "false"}, ttl=3600) or []
        n_pin_all = len(all_lg)
        leagues = [lg_ for lg_ in all_lg if _wanted(lg_.get("name", ""), c)]
        n_pin_lg = len(leagues)
        mus, mks = {}, {}
        for lg_ in leagues:
            mus[lg_["id"]] = pinnacle.c.get(f"{BASE}/leagues/{lg_['id']}/matchups") or []
            mks[lg_["id"]] = pinnacle.c.get(f"{BASE}/leagues/{lg_['id']}/markets/straight") or []
        pins = pin_matches(leagues, mus, mks, now, c)
    except Exception as e:  # noqa: BLE001
        log(f"Tennis: Pinnacle fel {type(e).__name__}: {e}")
    cands, unpaired = evaluate(kms, pins, c)
    new = record(lg, cands, c, now)
    update_closing(lg, cands, now, kms)
    # rättning: ESPN per tour och dag för spel som startat för minst 3 h sedan
    open_days = sorted({datetime.fromtimestamp(b["avspark"] + d * 86400, timezone.utc).strftime("%Y%m%d")
                        for b in lg.bets if b["status"] == "öppen" and now > b["avspark"] + 3 * 3600
                        and now < b["avspark"] + 14 * 86400 for d in (0, 1)})
    boards = []
    for day in open_days:
        for tour in ("atp", "wta"):
            try:
                boards.append(espn_get(f"https://site.api.espn.com/apis/site/v2/sports/tennis/{tour}/scoreboard?dates={day}"))
            except Exception as e:  # noqa: BLE001
                log(f"Tennis: ESPN {tour} {day} fel {type(e).__name__}: {e}")
    settled = settle(lg, espn_results(boards))
    lg.save()
    sm = summary(lg)
    log(f"Tennis (skugga): Kambi {len(kms)} matcher, Pinnacle {len(pins)} matcher i {n_pin_lg} ATP/WTA-ligor "
        f"(av {n_pin_all if n_pin_all is not None else '?'} tennisligor), ej ihopparade {unpaired}, "
        f"{len(cands)} sidor, {len(new)} nya skuggspel, {len(settled)} rättade; avgjorda {sm['avgjorda']}, "
        + (f"ROI {sm['roi']:+.1%}, CLV {sm['clv_pp']:+.2f} pe" if sm["roi"] is not None and sm["clv_pp"] is not None
           else "för lite data än"))
    for line in settled:
        log("  " + line)
    site = root / "site"
    site.mkdir(parents=True, exist_ok=True)
    (site / "tennis.json").write_text(json.dumps(rensa_nan({"uppdaterad_ts": now, "sammanfattning": sm,
                                                             "bets": lg.bets[-300:]}), ensure_ascii=False,
                                                 allow_nan=False), encoding="utf-8")
    _write_csv(site / "csv" / "tennis.csv", lg.bets)
    return {"new": new, "summary": sm, "unpaired": unpaired}


CSV_COLS = [("Bokförd", "bokford"), ("Start", "avspark"), ("Turnering", "liga"), ("Match", "match"),
            ("Spel", "spel_text"), ("Bolag", "bolag"), ("Odds", "odds"), ("Stängning", "stangning"),
            ("Pinnacle p", "pin_p"), ("Pinnacle stängning p", "pin_stang_p"), ("Edge", "edge"), ("Status", "status")]


def _write_csv(path: Path, bets: list[dict]) -> None:
    """site/csv/tennis.csv för Sheet (IMPORTDATA). Tider "ÅÅÅÅ-MM-DD HH:MM" (UTC), som övriga CSV:er."""
    import csv
    path.parent.mkdir(parents=True, exist_ok=True)

    def val(b, k):
        v = b.get(k)
        if k in ("bokford", "avspark") and v:
            return datetime.fromtimestamp(v, timezone.utc).strftime("%Y-%m-%d %H:%M")
        return v
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow([h for h, _ in CSV_COLS] + ["CLV (pe)"])
        for b in sorted(bets, key=lambda x: -(x.get("bokford") or 0)):
            clv = (b["pin_stang_p"] - 1 / b["odds"]) * 100 if b.get("pin_stang_p") and b.get("odds") else None
            w.writerow([val(b, k) for _, k in CSV_COLS] + [round(clv, 2) if clv is not None else None])
