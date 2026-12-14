"""NBA-props: Kambi-bolagen mot Pinnacles tvåsidiga spelarodds.

Marknader: poäng, returer, assist, trepoängare, PRA (poäng + returer + assist).
Samma regler som fotboll: odds 1,40–6,00, minst 5 % edge, ¼ Kelly, bokföring,
skuggspel och notiser. Bästa pris jämförs mot konsensus från de ANDRA
källorna (Pinnacle väger tyngst, Kambi räknas som en röst).
Rättning mot ESPN:s NBA-boxscore.
"""
from __future__ import annotations

import json
import re
import time
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .config import Config
from .ledger import Ledger
from .models import OddsQuote
from .scan import evaluate_event_market_only, load_settings
from .sources.http import JsonClient, SourceError
from .sources.kambi_public import BASES, KambiEvent
from .sources.pinnacle_public import BASE as PIN_BASE, PinnaclePublic, american_to_decimal
from .sources.props_text import name_key, person_name, same_match, same_person

NBA_MARKETS = ("points", "rebounds", "assists", "threes", "steals", "blocks", "pra", "pr", "ra", "pa")
NBA_LABEL = {"points": "Poäng", "rebounds": "Returer", "assists": "Assist",
             "threes": "Trepoängare", "steals": "Steals", "blocks": "Blocks",
             "pra": "PRA", "pr": "Poäng + returer", "ra": "Returer + assist",
             "pa": "Poäng + assist"}
EXCLUDE = ("quarter", "half", "1st", "2nd", "3rd", "4th", "first", "double", "triple",
           "turnover", "most", "team", "race", "odd", "even", "milestone",
           "highest", "lowest", "exact", "both", " or ", "&nbsp")
PIN_BASKETBALL = 4
SAMPLE: dict = {}
SPREADS: dict = {}       # match_id -> hemmalagets spread hos Pinnacle (huvudlinjen)
TOTALS: dict = {}        # match_id -> matchens total (poäng) hos Pinnacle (huvudlinjen), för nba_factors


def nba_market(label: str) -> str | None:
    s = label.lower()
    if any(w in s for w in EXCLUDE):
        return None
    if re.search(r"points?,? rebounds?,? (and|&|\+) assists?|pts\s*\+\s*rebs?\s*\+\s*asts?|\bpra\b", s):
        return "pra"
    if re.search(r"points?\s*(and|&|\+)\s*rebounds?|pts\s*\+\s*rebs?|\bp\+r\b", s):
        return "pr"
    if re.search(r"rebounds?\s*(and|&|\+)\s*assists?|rebs?\s*\+\s*asts?|\br\+a\b", s):
        return "ra"
    if re.search(r"points?\s*(and|&|\+)\s*assists?|pts\s*\+\s*asts?|\bp\+a\b", s):
        return "pa"
    if re.search(r"\+|&| and ", s):          # andra kombinationer (S+B …) används inte
        return None
    if "steal" in s:
        return "steals"
    if "block" in s:
        return "blocks"
    if "3-point" in s or "3 point" in s or "three" in s or "3pt" in s:
        return "threes"
    if "rebound" in s:
        return "rebounds"
    if "assist" in s:
        return "assists"
    if "point" in s:
        return "points"
    return None


# ---------------------------------------------------------------- Kambi
def kambi_nba_events(c: JsonClient, offering: str, market: str, hours: float
                     ) -> tuple[list[KambiEvent], bool]:
    raw = None
    for b in BASES:
        try:
            raw = c.get(f"{b}/{offering}/listView/basketball/nba/all/all/matches.json",
                        {"lang": "en_GB", "market": market, "useCombined": "true"})
        except SourceError:
            continue
        if raw is not None:
            break
    if raw is None:
        return [], False
    now = time.time()
    out = []
    for item in raw.get("events", []):
        ev = item.get("event", item)
        try:
            start = datetime.fromisoformat(ev["start"].replace("Z", "+00:00")).timestamp()
        except (KeyError, ValueError):
            continue
        if not (now < start < now + hours * 3600) or ev.get("state") not in (None, "NOT_STARTED"):
            continue
        out.append(KambiEvent(int(ev["id"]), ev.get("homeName", ""), ev.get("awayName", ""), start, "NBA"))
    return out, True


def kambi_nba_props(c: JsonClient, offering: str, book: str, market: str, ev: KambiEvent,
                    match_id: str) -> tuple[list[OddsQuote], dict[str, str]]:
    raw = None
    for b in BASES:
        try:
            raw = c.get(f"{b}/{offering}/betoffer/event/{ev.event_id}.json",
                        {"lang": "en_GB", "market": market, "includeParticipants": "true"})
        except SourceError:
            continue
        if raw is not None:
            break
    if not raw:
        return [], {}
    try:   # NBA sides/totals: matchmarknaderna finns i samma svar (inga extra anrop)
        from . import nba_sides
        nba_sides.KAMBI.setdefault(match_id, {})[book] = nba_sides.kambi_main(raw, ev.home, ev.away)
    except Exception:  # noqa: BLE001 – tillägg, får aldrig stoppa props
        pass
    now = time.time()
    qs, names = [], {}
    for bo in raw.get("betOffers", []):
        label = (bo.get("criterion", {}).get("englishLabel") or "").strip()
        mk = nba_market(label)
        if not mk:
            continue
        for o in bo.get("outcomes", []):
            if o.get("status", "OPEN") != "OPEN" or not o.get("odds") or o.get("line") is None:
                continue
            player = o.get("participant") or ""
            if not player or not (o.get("participantId") or o.get("participant")):
                continue
            t = (o.get("type") or "").upper()
            lab = (o.get("englishLabel") or o.get("label") or "").lower()
            if t == "OT_OVER" or lab == "over":
                side = "over"
            elif t == "OT_UNDER" or lab == "under":
                side = "under"
            else:
                continue
            line = o["line"] / 1000.0
            if abs(line - round(line)) < 1e-9:
                # Heltalslinje över/under: exakt N = återbetalning (push). Tidigare flyttades den till N−0,5,
                # vilket räknade push som vinst för över (överskattad sannolikhet). Push modelleras inte i
                # NBA-kedjan, så sådana linjer används inte (räknas i SAMPLE för loggen).
                SAMPLE["heltalslinjer_hoppade"] = SAMPLE.get("heltalslinjer_hoppade", 0) + 1
                continue
            pid = name_key(player)
            names.setdefault(pid, person_name(player))
            qs.append(OddsQuote(book=book, match_id=match_id, player_id=pid, market=mk, line=line,
                                side=side, odds=o["odds"] / 1000.0, ts=now, provider="kambi",
                                variant=label.lower()))
    return qs, names


# ---------------------------------------------------------------- Pinnacle
def pinnacle_nba(pin: PinnaclePublic, hours: float):
    leagues = pin.c.get(f"{PIN_BASE}/sports/{PIN_BASKETBALL}/leagues", {"all": "false"}, ttl=3600) or []
    nba = [lg for lg in leagues if lg.get("name", "").strip().upper() == "NBA"]
    evs = []
    for lg in nba:
        evs += pin.events(lg, hours)
    return evs


def pinnacle_nba_props(pin: PinnaclePublic, ev, match_id: str) -> tuple[list[OddsQuote], dict]:
    related = pin.c.get(f"{PIN_BASE}/matchups/{ev.matchup_id}/related") or []
    markets = pin.c.get(f"{PIN_BASE}/matchups/{ev.matchup_id}/markets/related/straight") or []
    now = time.time()
    SAMPLE.setdefault("pin_desc", [m.get("special", {}).get("description") for m in related
                                   if m.get("type") == "special"][:8])
    specials = {}
    for m in related:
        if m.get("type") != "special":
            continue
        sp = m.get("special", {})
        if "team" in (sp.get("category") or "").lower():
            continue
        desc = sp.get("description") or ""
        units = m.get("units") or ""
        inner = re.search(r"\((.*?)\)", desc)
        mk = nba_market(inner.group(1) if inner else f"{desc} {units}")
        if not mk:
            continue
        player = desc.split("(")[0].strip()
        # "LeBron James Total Points" -> "LeBron James"
        player = re.split(r"\s+(?:Total|Points|Rebounds|Assists|3 Point|Three|Pts|Rebs|Asts|Steals|"
                          r"Blocks|Made|Over|Under)\b", player)[0].strip()
        pmap = {p["id"]: (p.get("name") or "").lower() for p in m.get("participants", []) if "id" in p}
        specials[int(m["id"])] = (player, mk, pmap)
    qs, names = [], {}
    try:   # NBA sides/totals: Pinnacles moneyline, spread och total (samma svar)
        from . import nba_sides
        nba_sides.PIN[match_id] = nba_sides.pinnacle_main(markets, ev.matchup_id)
    except Exception:  # noqa: BLE001
        pass
    for mkt in markets:   # huvudspread (för utklassningsrisk i minutmodellen, nba_minutes)
        if (mkt.get("matchupId") == ev.matchup_id and mkt.get("type") == "spread" and mkt.get("period", 0) == 0
                and not mkt.get("isAlternate")):
            for pr in mkt.get("prices") or []:
                if pr.get("designation") == "home" and pr.get("points") is not None:
                    SPREADS[match_id] = float(pr["points"])
        if (mkt.get("matchupId") == ev.matchup_id and mkt.get("type") == "total" and mkt.get("period", 0) == 0
                and not mkt.get("isAlternate")):
            for pr in mkt.get("prices") or []:
                if pr.get("designation") == "over" and pr.get("points") is not None:
                    TOTALS[match_id] = float(pr["points"])
    for mkt in markets:
        sid = mkt.get("matchupId")
        if sid not in specials or mkt.get("isAlternate"):
            continue
        player, mk, pmap = specials[sid]
        for pr in mkt.get("prices", []):
            side = pmap.get(pr.get("participantId"), pr.get("designation") or "")
            if side not in ("over", "under") or pr.get("points") is None or pr.get("price") is None:
                continue
            if abs(float(pr["points"]) - round(float(pr["points"]))) < 1e-9:
                continue          # heltalslinje (push möjlig) – samma regel som för Kambi
            pid = name_key(player)
            names.setdefault(pid, person_name(player))
            qs.append(OddsQuote(book="pinnacle", match_id=match_id, player_id=pid, market=mk,
                                line=float(pr["points"]), side=side,
                                odds=round(american_to_decimal(float(pr["price"])), 3), ts=now,
                                provider="pinnacle", variant=mk))
    return qs, names


# ---------------------------------------------------------------- linjeflytt
# Överspridning per marknad (negativ binomial, form r): varians = μ + μ²/r.
# Modellversion (loggas på varje ny prognos). Byt vid metodändring; äldre rader behåller sin (eller ingen = legacy).
NBA_MODEL_VERSION = "2026-11-26-vikt0075"   # modellvikt 0,3 -> 0,075 (docs/archive/KVANTRAPPORT_NBA_2026-11-26.md); + skuggfält p_faktorer(_ra), f_*, traff_* (nba_factors, styr inte)
LAST_MODEL: dict = {}    # senaste skanningens modell per match (models, teams) – används av news.nba_teammate_fn
NB_R = {"points": 15, "rebounds": 10, "assists": 10, "threes": 8, "steals": 30, "blocks": 15,
        "pra": 15, "pr": 15, "ra": 12, "pa": 15}
MAX_LINE_GAP = {"points": 3.0, "pra": 4.0, "pr": 3.5, "ra": 2.5, "pa": 3.5}   # övriga: 1,5


def _mu_for(p: float, line: float, r: float) -> float:
    """Medelvärdet μ där P(X > line) = p för en negativ binomial med form r."""
    from .player_model import nb_over
    lo, hi = 0.01, 120.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if nb_over(mid, line, r) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


COMBO_PARTS = {"pra": ("points", "rebounds", "assists"), "pr": ("points", "rebounds"),
               "ra": ("rebounds", "assists"), "pa": ("points", "assists")}
# Korrelation mellan en spelares poäng, returer och assist i samma match (främst via speltiden).
COMBO_RHO = {frozenset(("points", "rebounds")): 0.30, frozenset(("points", "assists")): 0.40,
             frozenset(("rebounds", "assists")): 0.20}


def pinnacle_combos(quotes: list[OddsQuote], rho: dict | None = None) -> int:
    """Pinnacle saknar kombomarknader (PRA, PR, RA, PA). Räkna fram dem ur Pinnacles egna linjer för
    poäng, returer och assist: varje dels medel μ (ur Pinnacles pris utan marginal), varians för negativ
    binomial, plus korrelation mellan delarna; summan anpassas till en negativ binomial med samma medel
    och varians. Läggs in som egen referens "pinnacle_komb" (egen grupp, inte "pinnacle": skärpan är
    härledd, inte Pinnacles egen prissättning) på Kambis kombolinjer. Returnerar antal linjer."""
    from .market import devig_power
    from .player_model import nb_over
    rho = rho or COMBO_RHO
    pin: dict[tuple, dict[float, dict[str, float]]] = defaultdict(lambda: defaultdict(dict))
    combo_lines: set[tuple] = set()
    match_id = None
    for q in quotes:
        match_id = q.match_id
        if q.book == "pinnacle" and not str(q.variant).startswith("flyttad"):
            pin[(q.player_id, q.market)][q.line][q.side] = q.odds
        elif q.provider == "kambi" and q.market in COMBO_PARTS:
            combo_lines.add((q.player_id, q.market, q.line))
    added = 0
    now = time.time()
    for pid, mk, line in combo_lines:
        parts = []
        for part in COMBO_PARTS[mk]:
            lines = {ln: d for ln, d in pin.get((pid, part), {}).items() if "over" in d and "under" in d}
            if not lines:
                break
            ln = min(lines, key=lambda x: abs(x - (line / len(COMBO_PARTS[mk]))))   # huvudlinjen räcker
            p_over = devig_power((lines[ln]["over"], lines[ln]["under"]))[0]
            r = NB_R.get(part, 15)
            mu = _mu_for(p_over, ln, r)
            parts.append((part, mu, mu + mu * mu / r))
        if len(parts) != len(COMBO_PARTS[mk]):
            continue
        m = sum(x[1] for x in parts)
        v = sum(x[2] for x in parts)
        for i in range(len(parts)):
            for j in range(i + 1, len(parts)):
                v += 2 * rho.get(frozenset((parts[i][0], parts[j][0])), 0.0) * (parts[i][2] * parts[j][2]) ** 0.5
        if v <= m * 1.01:
            continue
        r_sum = m * m / (v - m)
        p_new = nb_over(m, line, r_sum)
        if not 0.03 < p_new < 0.97:
            continue
        for side, pr in (("over", p_new), ("under", 1 - p_new)):
            quotes.append(OddsQuote("pinnacle_komb", match_id, pid, mk, line, side, 1 / pr, now,
                                    provider="pinnacle_komb", variant="kombination av Pinnacles delar"))
        added += 1
    return added


def interpolate_pinnacle(quotes: list[OddsQuote], moved: set | None = None) -> int:
    """Lägg till Pinnacle-sannolikhet på Kambis linjer när Pinnacle har en närliggande linje.

    Pinnacles marginalfria pris på deras linje ger spelarens väntade värde μ; därifrån
    räknas P(över Kambis linje). Läggs in som marginalfria över/under-odds från "pinnacle".
    """
    from .market import devig_power
    from .player_model import nb_over

    def mu_for(p, line, r):
        lo, hi = 0.01, 120.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if nb_over(mid, line, r) < p:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    pin: dict[tuple, dict[float, dict[str, float]]] = defaultdict(lambda: defaultdict(dict))
    kambi_lines: set[tuple] = set()
    match_id = None
    for q in quotes:
        match_id = q.match_id
        if q.book == "pinnacle":
            pin[(q.player_id, q.market)][q.line][q.side] = q.odds
        elif q.provider == "kambi":
            kambi_lines.add((q.player_id, q.market, q.line))
    added = 0
    now = time.time()
    for pid, mk, line in kambi_lines:
        lines = {ln: d for ln, d in pin.get((pid, mk), {}).items() if "over" in d and "under" in d}
        if not lines or line in lines:
            continue
        ln = min(lines, key=lambda x: abs(x - line))
        if abs(ln - line) > MAX_LINE_GAP.get(mk, 1.5):
            continue
        p_over = devig_power((lines[ln]["over"], lines[ln]["under"]))[0]
        r = NB_R.get(mk, 40)
        p_new = nb_over(mu_for(p_over, ln, r), line, r)
        if not 0.03 < p_new < 0.97:
            continue
        if moved is not None:
            moved.add((pid, mk, line))
        for side, pr in (("over", p_new), ("under", 1 - p_new)):
            quotes.append(OddsQuote("pinnacle", match_id, pid, mk, line, side, 1 / pr, now,
                                    provider="pinnacle", variant=f"flyttad från {ln:g}"))
        added += 1
    return added


# ---------------------------------------------------------------- rättning
ESPN_NBA = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba"
BOX_KEYS = {"points": ("PTS",), "rebounds": ("REB",), "assists": ("AST",), "threes": ("3PT",),
            "steals": ("STL",), "blocks": ("BLK",)}
COMBOS = {"pra": ("PTS", "REB", "AST"), "pr": ("PTS", "REB"), "ra": ("REB", "AST"), "pa": ("PTS", "AST")}


def _box_value(labels: list[str], stats: list[str], market: str) -> float | None:
    def get(key):
        if key not in labels:
            return None
        v = stats[labels.index(key)]
        if key == "3PT":                     # "3-7" = 3 träffar av 7
            v = str(v).split("-")[0]
        try:
            return float(v)
        except ValueError:
            return None
    if market in COMBOS:
        parts = [get(k) for k in COMBOS[market]]
        return None if None in parts else sum(parts)
    return get(BOX_KEYS[market][0])


def settle_nba(ledger: Ledger, c: JsonClient, now: float | None = None) -> list[str]:
    now = now or time.time()
    log, cache = [], {}
    for b in ledger.bets:
        if b["status"] != "öppen" or not b.get("avspark") or now < b["avspark"] + 3.5 * 3600:
            continue
        mid = b["match_id"]
        if mid not in cache:
            cache[mid] = None
            for d in (0, -1):
                day = (datetime.fromtimestamp(b["avspark"], timezone.utc) + timedelta(days=d)).strftime("%Y%m%d")
                try:
                    board = c.get(f"{ESPN_NBA}/scoreboard", {"dates": day}, ttl=1800) or {}
                except SourceError:
                    continue
                for ev in board.get("events", []):
                    comp = (ev.get("competitions") or [{}])[0]
                    t = {x.get("homeAway"): x.get("team", {}).get("displayName", "") for x in comp.get("competitors", [])}
                    st = datetime.fromisoformat(ev["date"].replace("Z", "+00:00")).timestamp()
                    if same_match(b["hemma"], b["borta"], b["avspark"], t.get("home", ""), t.get("away", ""), st) \
                            and ev.get("status", {}).get("type", {}).get("completed"):
                        try:
                            cache[mid] = c.get(f"{ESPN_NBA}/summary", {"event": ev["id"]}, ttl=3600)
                        except SourceError:
                            pass
                if cache[mid]:
                    break
        summ = cache[mid]
        if not summ:
            continue
        found = None
        for team in (summ.get("boxscore") or {}).get("players", []) or []:
            for grp in team.get("statistics", []) or []:
                labels = grp.get("labels") or grp.get("names") or []
                for a in grp.get("athletes", []) or []:
                    if same_person((a.get("athlete") or {}).get("displayName", ""), b["spelare"]):
                        found = (labels, a)
        if not found:
            # Saknat resultat är inte automatiskt DNP: kan vara namnskillnad eller ofullständig boxscore.
            # Vänta 48 h; därefter struken med tydlig markering (ingen gissning om utfallet).
            if now < b["avspark"] + 48 * 3600:
                log.append(f"NBA: hittar inte {b['spelare']} i boxscore ({b['match']}) – väntar")
                continue
            ledger.settle(b, None, played=False)
            b["struken_orsak"] = "spelaren hittades inte i ESPN:s boxscore inom 48 h"
            log.append(f"NBA struken (ej hittad): {b['spelare']} ({b['match']})")
            continue
        labels, a = found
        stats = a.get("stats") or []
        if a.get("didNotPlay") or not stats:
            ledger.settle(b, None, played=False)
            b["struken_orsak"] = "DNP enligt ESPN"
            continue
        val = _box_value(labels, stats, b["marknad"])
        if val is None:
            log.append(f"NBA rättning: statistik saknas för {b['spelare']} ({labels})")
            continue
        ledger.settle(b, int(val), True)
        log.append(f"NBA rättad: {b['spelare']} {b['marknad']} över {b['linje']} -> {b['status']} ({val:g})")
    return log


# ---------------------------------------------------------------- skanning
def live_blocked_markets(root: Path, settings: dict) -> set[str]:
    """NBA-marknader som inte får LIVE-spel: status "degraded" i förra skanningens nba_utvardering.json.

    Spärren följer de marknadsbaserade spelens skarpa CLV (status_marknad), inte modelltestet.
    Bara äldre filer utan nyckeln faller tillbaka på modelltestet; en tom status_marknad betyder
    "inga marknadsspel än" och ska inte låta modelltestets degraded spärra LIVE (2026-12-12).
    Saknad eller trasig fil = ingen spärr. settings live_block_degraded=false stänger av spärren."""
    if not settings.get("live_block_degraded", True):
        return set()
    try:
        ev = json.loads((root / "nba_utvardering.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return set()
    mstat = ev["status_marknad"] if "status_marknad" in ev else ev.get("status", {})
    return {mk for mk, st in (mstat or {}).items() if st == "degraded"}


def nba_scan(root: Path, settings_path: Path) -> dict:
    from .free_scan import Diag, _unify_players
    settings = load_settings(settings_path)
    settings["kambi_hint_prefixes"] = list(set(settings["kambi_hint_prefixes"])
                                           | set(settings["kambi_offerings"].values()))
    cfg = Config()
    diag = Diag(dir=root / "diagnos_nba")
    diag.log(time.strftime("NBA-skanning %Y-%m-%d %H:%M"))
    hours = settings.get("nba_hours_ahead", 30)
    kc = JsonClient(root / ".cache_odds", ttl_s=90)
    working, events = {}, []
    for code, book in settings["kambi_offerings"].items():
        try:
            evs, ok = kambi_nba_events(kc, code, settings["kambi_market"], hours)
        except SourceError as e:
            diag.log(f"Kambi {book} ({code}) NBA: FEL {e}")
            continue
        if ok:
            working[code] = book
            if not events:
                events = evs
    diag.log(f"Kambi NBA: {len(events)} matcher, bolag: {', '.join(sorted(set(working.values())))}")
    t0 = time.time()
    per = {}
    for ev in sorted(events, key=lambda e: e.start)[: settings.get("nba_max_events", 15)]:
        evd = {"id": f"nba{ev.event_id}", "home_team": ev.home, "away_team": ev.away,
               "commence_time": ev.start, "league": "NBA"}
        qs_all, names = [], {}
        for code, book in working.items():
            try:
                qs, nm = kambi_nba_props(kc, code, book, settings["kambi_market"], ev, evd["id"])
            except SourceError:
                continue
            qs_all += qs
            names.update(nm)
        per[ev.event_id] = (evd, qs_all, names)
    diag.log(f"NBA tid: Kambi-props {time.time() - t0:.0f} s")
    t0 = time.time()
    try:
        pin = PinnaclePublic(JsonClient(root / ".cache_odds", ttl_s=60, min_interval_s=0.6))
        pevs = pinnacle_nba(pin, hours)
        n = 0
        for evd, qs_all, names in per.values():
            pe = next((p for p in pevs if same_match(evd["home_team"], evd["away_team"], evd["commence_time"],
                                                     p.home, p.away, p.start)), None)
            if not pe:
                continue
            try:
                qs, nm = pinnacle_nba_props(pin, pe, evd["id"])
            except SourceError:
                continue
            n += len(qs)
            qs_all += qs
            names.update(nm)
        diag.log(f"Pinnacle NBA: {len(pevs)} matcher, {n} spelarodds ({time.time() - t0:.0f} s)")
    except Exception as e:
        diag.log(f"Pinnacle NBA: FEL {type(e).__name__}: {e}")
    if settings.get("use_kalshi", True):
        try:
            from .sources import kalshi
            kl = kalshi.fetch(JsonClient(root / ".cache_odds", ttl_s=120, min_interval_s=1.2), settings, diag)
            diag.log(f"Kalshi: {kalshi.add_to_events(per, kl, time.time())} linjer kopplade till matcher")
        except Exception as e:   # tillägg – får aldrig stoppa skanningen
            diag.log(f"Kalshi: FEL {type(e).__name__}: {str(e)[:200]}")
    try:
        from .sources.us_books import add_us_books
        add_us_books(root, per, settings, diag)
    except Exception as e:   # DK/FD är ett tillägg – får aldrig stoppa skanningen
        diag.log(f"DK/FD: FEL {type(e).__name__}: {str(e)[:200]}")
    try:   # SportsGameOdds: FanDuel, DraftKings, ESPN BET, Caesars, BetMGM, Bovada (referens)
        from .sources.sgo import add_sgo
        add_sgo(root, per, diag)
    except Exception as e:   # tillägg – får aldrig stoppa skanningen
        diag.log(f"SportsGameOdds: FEL {type(e).__name__}: {str(e)[:200]}")
    if settings.get("use_espn_dk", True):
        try:   # DraftKings via ESPN:s öppna API (ingen nyckel) – oberoende referens
            from .sources.espn_dk import add_espn_dk
            add_espn_dk(root, per, diag)
        except Exception as e:   # tillägg – får aldrig stoppa skanningen
            diag.log(f"DraftKings via ESPN: FEL {type(e).__name__}: {str(e)[:200]}")
    rows = []
    mc = Counter()
    n_exact = n_moved = n_komb = 0
    sample_done = False
    if settings.get("nba_closing_archive", True):
        try:   # skarpa stängningsodds för alla linjer (backtest-underlag); före interpolering
            from .stang_arkiv import run as archive_run
            for _evd, _qs, _nm in per.values():
                _unify_players(_qs, _nm)
            archive_run(root, per, time.time(), diag)
        except Exception as e:  # noqa: BLE001 – arkivet får aldrig stoppa skanningen
            diag.log(f"Stängningsarkiv: FEL {type(e).__name__}: {str(e)[:200]}")
    for evd, qs_all, names in per.values():
        if not sample_done and qs_all:
            kn = sorted({q.player_id for q in qs_all if q.provider == "kambi"})[:6]
            pn = sorted({q.player_id for q in qs_all if q.book == "pinnacle"})[:6]
            diag.log(f"NBA namnexempel {evd['home_team']}: Kambi {kn} | Pinnacle {pn}")
            sample_done = True
        _unify_players(qs_all, names)
        pin_keys = {(q.player_id, q.market, q.line) for q in qs_all if q.book == "pinnacle"}
        n_exact += len({(q.player_id, q.market, q.line) for q in qs_all if q.provider == "kambi"} & pin_keys)
        moved_keys: set = set()
        n_moved += interpolate_pinnacle(qs_all, moved_keys)
        if settings.get("nba_pinnacle_combos", True):
            n_komb += pinnacle_combos(qs_all, {frozenset(k.split("+")): v for k, v in
                                                settings.get("nba_combo_rho", {}).items()} or None)
        evd["_moved"] = moved_keys
        mc.update(f"{q.book}:{q.market}" for q in qs_all if q.book in ("unibet", "pinnacle"))
        if qs_all:
            res = evaluate_event_market_only(evd, qs_all, names, settings, cfg, time.time(), "NBA")
            for r in res:
                c = r.row.decision.cand
                if (c.player_id, c.market, c.line) in evd.get("_moved", set()):
                    r.row.decision.reasons.append("Pinnacles linje flyttad – skuggspel tills flytten är verifierad")
                    if r.row.decision.playable:
                        r.row.decision.playable, r.row.decision.stake = False, 0.0
            rows += res
    if SAMPLE.get("pin_desc"):
        diag.log(f"NBA Pinnacle-exempel: {SAMPLE['pin_desc']}")
    diag.log(f"NBA linjer: {n_exact} med samma linje hos Pinnacle, {n_moved} flyttade från närliggande linje, "
             f"{n_komb} kombolinjer (PRA/PR/RA/PA) räknade ur Pinnacles poäng/returer/assist")
    diag.log("NBA-odds (unibet/pinnacle) per marknad: " + ", ".join(f"{k} {v}" for k, v in sorted(mc.items())))
    rows.sort(key=lambda r: -r.row.decision.cand.edge)
    test_rows = []
    if settings.get("nba_model", True):
        try:
            test_rows = model_test_rows(root, rows, per, settings, cfg, diag)
        except Exception as e:  # modellen får aldrig stoppa skanningen
            import traceback
            diag.log(f"NBA-modell: FEL {type(e).__name__}: {e}")
            diag.lines.append(traceback.format_exc())
    # Marknader: Pinnacle är referens där Pinnacle har marknaden (points, rebounds, assists, threes);
    # för övriga (steals, blocks, pr, pra, ra, pa) är DraftKings m.fl. referens (Pinnacle saknar dem).
    # nba_markets_off stänger av en marknad helt; nba_play_markets = vilka som får bli spel.
    off = set(settings.get("nba_markets_off", []))
    rows = [r for r in rows if r.row.decision.cand.market not in off]
    test_rows = [r for r in test_rows if r.row.decision.cand.market not in off]
    play_mk = set(settings.get("nba_play_markets", NBA_MARKETS))
    for r in rows:
        d = r.row.decision
        if d.cand.market not in play_mk and d.playable:
            d.playable, d.stake = False, 0.0
            d.reasons.append("marknaden avstängd för spel (nba_play_markets) – bara skuggspel")
        # Kombos (PRA/PR/RA/PA): Pinnacle-kombinationen är härledd (korrelationerna inte uppmätta än) och får
        # inte ensam bära ett spel – minst två oberoende referenser (t.ex. DraftKings/FanDuel + kombinationen).
        elif d.cand.market in COMBO_PARTS and d.playable and (r.n_groups or 0) < settings.get("nba_combo_min_groups", 2):
            d.playable, d.stake = False, 0.0
            d.reasons.append(f"kombo med bara {r.n_groups or 0} referens – kräver minst "
                             f"{settings.get('nba_combo_min_groups', 2)} (Pinnacle-kombinationen räcker inte ensam)")
    try:
        n_an = attach_analysis(rows, test_rows, per)
        diag.log(f"NBA analyssida: {n_an} ben med analys")
    except Exception as e:  # noqa: BLE001 – webbtillägg, får aldrig stoppa skanningen
        diag.log(f"NBA analyssida: fel {type(e).__name__}: {e}")
    from .clv_signal import History, apply as clv_apply
    hist = History(root / "nba_historik.json")
    hist.update(rows, time.time())
    n_clv = clv_apply(rows, hist, settings)
    hist.save(time.time())
    diag.log(f"NBA CLV-signal: {n_clv} ben släppta")
    from .clv_signal import pause_live
    n_paused = pause_live(rows, settings)
    if n_paused:
        diag.log(f"Live pausat: {n_paused} spelbara ben bokförs som skuggspel")
    # Lagnyheter: ESPN:s skadelista vid varje skanning (out/doubtful stoppas, questionable markeras)
    from .news import block_nba, nba_injuries, nba_status_fn, recheck
    injuries = nba_injuries(JsonClient(root / ".cache_odds", ttl_s=600))
    nb, nw = block_nba(rows, injuries)
    nb2, _ = block_nba(test_rows, injuries)
    diag.log(f"NBA lagnyheter: {len(injuries)} spelare på skadelistan, {nb + nb2} ben stoppade, {nw} markerade (questionable)")
    try:   # färsk lagnyhet: under-spel på lagkamraterna väntar tills referensen hunnit reagera
        from .news import hold_after_teammate_news, nba_injury_list as _inj_list
        n_hold = hold_after_teammate_news(rows, _inj_list(JsonClient(root / ".cache_odds", ttl_s=600)), LAST_MODEL,
                                          time.time(), settings.get("nba_news_hold_min", 45))
        if n_hold:
            diag.log(f"NBA lagnyheter: {n_hold} under-spel väntar (lagkamrat nyss ute, referensen kan släpa)")
    except Exception as e:  # noqa: BLE001 – får aldrig stoppa skanningen
        diag.log(f"NBA lagnyheter (vänta): fel {type(e).__name__}: {e}")
    from .clv_signal import final_rules, taken_players
    nr = final_rules(rows, settings, hist, "nba", taken_players(Ledger(root / "nba_bokforing_v2.json")))
    nt = final_rules(test_rows, settings, None, "", taken_players(Ledger(root / "nba_modelltest.json")))
    diag.log(f"NBA spelregler: stoppade {nr} (modelltest {nt})")
    playable = [r for r in rows if r.row.decision.playable and r.row.decision.show]
    diag.log(f"NBA: {len(playable)} spelbara ben av {len(rows)}")
    for r in playable[:10]:
        c = r.row.decision.cand
        diag.log(f"NBA SPEL: {r.match} | {c.player_name} {c.market} {'under' if c.best.side == 'under' else 'över'} {c.line} | {c.best.book} "
                 f"{c.best.odds:.2f} | p {c.p:.1%} | edge {c.edge:.1%}")
    evd_by_id = {v[0]["id"]: v[0] for v in per.values()}
    ledger = Ledger(root / "nba_bokforing_v2.json")   # v2: efter rättad linjeflytt
    new = ledger.record(rows, evd_by_id)
    ledger.update_closing(rows, time.time())
    shadow = Ledger(root / "nba_skugga_v2.json")
    # Golv 4 % (20/11, = C Tier): 1 036 skuggspel på 2–4 % gav ROI +0,3 % och CLV +0,4 – frågan är besvarad.
    # Marknadens kalibrering följs i stället i kalibreringsloggen (nba_kalibrering.py), som har alla ben.
    sh_min = settings.get("nba_shadow_min_edge", 0.04)
    shadow.record(rows, evd_by_id, predicate=lambda r: (not r.row.decision.playable and r.row.decision.show
                                                       and (r.row.decision.cand.edge >= sh_min or any(
                                                           "live pausat" in x for x in r.row.decision.reasons))))
    shadow.update_closing(rows, time.time())
    test = Ledger(root / "nba_modelltest.json")
    test.record(test_rows, evd_by_id)
    test.update_closing(test_rows, time.time())
    # LIVE: hårt sållade spel som faktiskt spelas (bara dessa skickas som notis)
    from .live import record_live, select_live
    live = Ledger(root / "nba_live.json")
    # Status per marknad från förra skanningens utvärdering (nba_eval): "degraded" ger inga LIVE-spel.
    blocked = live_blocked_markets(root, settings)
    if blocked:
        diag.log(f"NBA LIVE: marknader med status degraded (inga LIVE-spel): {', '.join(sorted(blocked))}")
    sharp_lines = None
    if settings.get("live_require_sharp", True):
        sb = settings.get("sharp_book", "pinnacle")
        # Referenslinje för LIVE: Pinnacle där Pinnacle har marknaden; DraftKings (eller kombos räknade ur
        # Pinnacles delar) för marknader Pinnacle saknar (steals, blocks, pr, pra, ra, pa) – man kan inte jämföra mot ett bolag som inte erbjuder marknaden.
        pin_mk = set(settings.get("nba_pinnacle_markets", ["points", "rebounds", "assists", "threes"]))
        dk_books = set(settings.get("nba_dk_books", ["us_draftkings", "oa_us_draftkings"]))
        sharp_lines = {(q.match_id, q.player_id, q.market, q.line) for _e, qs, _n in per.values() for q in qs
                       if q.book == sb or (q.market not in pin_mk and (q.book in dk_books or q.book == "pinnacle_komb"))}
    live_rows = select_live(rows, test_rows, dict(settings, live_blocked_markets=sorted(blocked)), live, sharp_lines)         if settings.get("live_on", True) else []
    new_live = record_live(live, live_rows, rows, evd_by_id)
    try:   # Official Bets: analysen (radarradens) sparas på LIVE-spelet fram till start, så den finns kvar efteråt
        from .ledger import bet_key as _bk
        by_k = {_bk(r): r for r in rows if getattr(r, "analys", None) is not None}
        t_an = time.time()
        # 24/11: även Spel- och Skuggboken (matar A/B/C Tier-korten), så att korten får matchlogg/form-staplar.
        for book in (live, ledger, shadow):
            for b in book.bets:
                r = by_k.get(b["key"])
                if r is not None and b.get("status") == "öppen" and (b.get("avspark") or 0) > t_an:
                    b["analys"], b["prognos"] = r.analys, getattr(r, "expected", None)
                    b["analys_ts"] = t_an
    except Exception as e:  # noqa: BLE001 – webbtillägg, får aldrig stoppa skanningen
        diag.log(f"NBA analys på LIVE-spel: fel {type(e).__name__}: {e}")
    recheck(live, nba_status_fn(injuries), settings, "NBA", True, diag.log)
    from .news import nba_injury_list, nba_teammate_fn
    recheck(live, nba_teammate_fn(LAST_MODEL, nba_injury_list(JsonClient(root / ".cache_odds", ttl_s=600)), NB_R),
            settings, "NBA", True, diag.log, field="nyhet_lag")
    diag.log(f"NBA LIVE: {len(live_rows)} spel uppfyller live-kraven, {len(new_live)} nya bokförda live")
    for b in new_live:
        diag.log(f"NBA LIVE SPEL: {b['match']} | {b['spelare']} {b['marknad']} {b['sida']} {b['linje']} | "
                 f"{b['bolag']} {b['odds']:.2f} | edge {b['edge']:.1%} | {round(b['insats_pct'] / 0.01, 1)}u")
    # Versionsmärkning: varje ny prognos får modellversion och prognostid (gamla rader ändras inte).
    t_now = time.time()
    for lg in (ledger, shadow, test, live):
        for b in lg.bets:
            if "modellversion" not in b and (b.get("bokford") or 0) > t_now - 900:
                b["modellversion"] = NBA_MODEL_VERSION
                b["prognos_ts"] = b.get("bokford")
    try:   # CLV mot skarp stängning (Pinnacle/DK-referensen + Pinnacle och DK var för sig)
        from .skarp_clv import refresh as skarp_refresh
        n_sk = skarp_refresh((ledger, shadow, test, live), hist.d, time.time(),
                             [q for _e, qs, _n in per.values() for q in qs])
        diag.log(f"NBA skarp stängning: {n_sk} spel uppdaterade")
    except Exception as e:  # noqa: BLE001 – får aldrig stoppa skanningen
        diag.log(f"NBA skarp stängning: FEL {type(e).__name__}: {e}")
    ec = JsonClient(root / ".cache_odds", ttl_s=900)
    for lg in (ledger, shadow, test, live):
        try:
            for line in settle_nba(lg, ec):
                diag.log(line)
        except Exception as e:
            diag.log(f"NBA rättning: {type(e).__name__}: {e}")
        lg.save()
    try:   # inlärd blandning modell/marknad – skattas på avgjorda modelltestrader, används av NÄSTA skanning
        from .nba_minutes import save_stack
        save_stack(root, test.bets)
    except Exception as e:  # noqa: BLE001
        diag.log(f"NBA stackning: fel {type(e).__name__}: {e}")
    try:   # kalibreringen: rätta loggen och skatta om (används av NÄSTA skanning – alltid framåtriktat)
        from .nba_kalibrering import fit as kalib_fit, settle as kalib_settle, summary as kalib_summary
        n_k = kalib_settle(root, ec)
        diag.log(f"NBA kalibrering: {n_k} nya rättade ben; " + kalib_summary(kalib_fit(root)))
    except Exception as e:  # noqa: BLE001 – får aldrig stoppa skanningen
        diag.log(f"NBA kalibrering: fel {type(e).__name__}: {e}")
    try:   # utvärdering på framåtriktad data + status per marknad (används av nästa skanning)
        from .nba_eval import evaluate as nba_evaluate, markdown as nba_md
        ev = nba_evaluate(root)
        (root / "nba_utvardering.json").write_text(json.dumps(ev, ensure_ascii=False), encoding="utf-8")
        (root / "nba_utvardering.md").write_text(nba_md(ev), encoding="utf-8")
        diag.log("NBA LIVE-status per marknad (skarp CLV, marknadsspel): "
                 + ", ".join(f"{k} {v}" for k, v in sorted((ev.get("status_marknad") or {}).items())))
        diag.log("NBA modellstatus per marknad (modelltest, styr inte): "
                 + ", ".join(f"{k} {v}" for k, v in sorted(ev["status"].items())))
    except Exception as e:  # noqa: BLE001 – utvärderingen får aldrig stoppa skanningen
        diag.log(f"NBA utvärdering: fel {type(e).__name__}: {e}")
    if settings.get("nba_sides_enabled", True):
        try:   # NBA sides & totals mot Pinnacle (moneyline, spread, totala poäng)
            from .nba_sides import run as nba_sides_run
            nba_sides_run(root, [v[0] for v in per.values()], settings, diag, SPREADS)
        except Exception as e:  # noqa: BLE001 – får aldrig stoppa skanningen
            diag.log(f"NBA sides/totals: FEL {type(e).__name__}: {e}")
    diag.save()
    return {"rows": rows, "playable": playable, "ledger": ledger, "shadow": shadow, "test": test,
            "live": live, "live_rows": live_rows,
            "evd": evd_by_id, "diag": diag, "new": new}


def attach_analysis(rows: list, test_rows: list, per: dict) -> int:
    """Webbens analyspanel: modelltestens analys (samma ben) + odds per bolag för linjen, på radarns rader."""
    def key(r):
        c = r.row.decision.cand
        return (c.match_id, c.player_id, c.market, c.line, c.best.side)

    by_key = {key(t): t.analys for t in test_rows if getattr(t, "analys", None)}
    books: dict[tuple, dict] = {}
    for _evd, qs, _names in per.values():
        for q in qs:
            b = books.setdefault((q.match_id, q.player_id, q.market, q.line), {}).setdefault(q.book, {})
            if q.side in ("over", "under") and (q.side not in b or q.ts >= b.get("_ts_" + q.side, 0)):
                b[q.side] = round(q.odds, 3)
                b["_ts_" + q.side] = q.ts
    from .skarp_clv import book_probs
    bp_all = book_probs([q for _evd, qs, _names in per.values() for q in qs])
    n = 0
    for r in rows:
        k = key(r)
        an = dict(by_key.get(k) or {})
        # Referensbolagen för vår sida (rättvisa sannolikheter): Pinnacle och DraftKings, omräknade från
        # närliggande linje när bolaget inte har exakt vår linje.
        bp = bp_all.get(k[:4]) or {}
        under = k[4] == "under"
        side_p = lambda p: None if p is None else (1.0 - p if under else p)   # noqa: E731
        an["ref"] = {"pin_p": side_p(bp.get("pinnacle")), "dk_p": side_p(bp.get("draftkings")),
                     "pin_linje": bp.get("_pinnacle_linje"), "dk_linje": bp.get("_draftkings_linje"),
                     "pin_flyttad": bool(bp.get("_pin_flyttad")), "pin_komb": bool(bp.get("_pin_komb"))}
        tab = books.get(k[:4]) or {}
        an["odds_bolag"] = sorted(({"bolag": bk, "over": v.get("over"), "under": v.get("under")}
                                   for bk, v in tab.items()), key=lambda x: x["bolag"])
        r.analys = an
        n += bool(by_key.get(k))
    return n


# ---------------------------------------------------------------- modelltest
def coherent_blend(p_mod_over: float, p_mkt_over: float, offset: float, w0: float, dq: float = 1.0
                   ) -> tuple[float, float, float]:
    """Modell + marknad för en halvlinje – EN blandad över-sannolikhet, under = komplementet.

    Allt räknas i över-orientering: nivåjusteringen (offset, log-odds) dras av från modellens
    P(över), vikten bestäms av skillnaden mot marknadens P(över), och blandningen görs i log-odds.
    Returnerar (modell P(över) efter nivåjustering, slutlig P(över), vikt).
    Rättning 2026-11-11: tidigare gjordes justeringen per sida, så P(över) + P(under) blev ≠ 1.
    """
    from .market import inv_logit, logit
    pm = inv_logit(logit(min(max(p_mod_over, 1e-4), 1 - 1e-4)) - offset)
    w = w0 * dq * (0.5 if abs(logit(pm) - logit(p_mkt_over)) > 1.0 else 1.0)
    return pm, inv_logit(w * logit(pm) + (1 - w) * logit(p_mkt_over)), w


def model_test_rows(root: Path, rows: list, per: dict, settings: dict, cfg: Config, diag) -> list:
    """Modellens sannolikhet vägd mot marknaden (log-odds). Nivån kalibreras mot marknaden
    per marknad (trimmat snitt), så modellen bara bidrar med skillnader mellan spelare."""
    import dataclasses
    from statistics import mean

    from .decision import Candidate, evaluate
    from .market import inv_logit, logit
    from .nba_model import NbaModel, match_model_player
    from .pipeline import Row
    from .player_model import nb_over
    from .scan import ScanRow

    nm = NbaModel(JsonClient(root / ".cache_odds", ttl_s=3600, min_interval_s=0.2), root / "espn_nba")
    models: dict[str, dict] = {}
    teams = {}
    n_found = 0
    for evd, _qs, _names in per.values():
        hit = nm.find_event(evd["home_team"], evd["away_team"], evd["commence_time"])
        if not hit:
            continue
        n_found += 1
        th, ta = (nm.team(t, evd["commence_time"]) for t in hit)
        teams[evd["id"]] = (th, ta)
    allowed = [t.allowed for pair in teams.values() for t in pair if t]
    league = mean(allowed) if allowed else 114.0
    for mid, (th, ta) in teams.items():
        evd = next(v[0] for v in per.values() if v[0]["id"] == mid)
        m = {}
        sp = SPREADS.get(mid)
        if th:
            m.update(nm.expected(th, ta, evd["commence_time"], league, sp))
        if ta:
            m.update(nm.expected(ta, th, evd["commence_time"], league, sp))
        models[mid] = m
    LAST_MODEL.update(models=models, teams=teams)   # för lagnyheter (rollförändring när en lagkamrat blir out)
    # Faktormodell (skugga, nba_factors): position, tempo, marknadens lagtotal, användning, schema, motståndare.
    from .nba_factors import FactorModel, factor_summary
    from .nba_minutes import blowout_minutes
    fm = FactorModel(nm)
    fmodels: dict[str, dict] = {}
    try:
        fm.set_league([t for pair in teams.values() for t in pair if t])
        for mid, (th, ta) in teams.items():
            evd = next(v[0] for v in per.values() if v[0]["id"] == mid)
            sp, tot = SPREADS.get(mid), TOTALS.get(mid)
            f = {}
            for t, o, home in ((th, ta, True), (ta, th, False)):
                if not t:
                    continue
                e = fm.expected(t, o, evd["commence_time"], home, tot, sp)
                bo = blowout_minutes({k: x["_min"] for k, x in e.items()}, sp)
                for k, x in e.items():
                    x["_min_bo"] = bo[k]
                    x["_team"], x["_opp"], x["_home"] = t, (o.team_id if o else None), home
                f.update(e)
            fmodels[mid] = f
        n_tot = sum(1 for mid in teams if TOTALS.get(mid) is not None)
        diag.log(f"NBA faktormodell (skugga): {sum(len(f) for f in fmodels.values())} spelare, Pinnacle-total för "
                 f"{n_tot} av {len(teams)} matcher, ligatempo {fm.league['pace']:.1f}" if fm.league else
                 "NBA faktormodell (skugga): ingen ligabaslinje (boxscores i äldre format?)")
    except Exception as e:  # noqa: BLE001 – skuggmodellen får aldrig stoppa skanningen
        diag.log(f"NBA faktormodell: fel {type(e).__name__}: {e}")
        fmodels = {}
    # Spelarbetyg (skugga, 15/11): hela säsongens takt per minut med långsam glömska och starkare krympning
    # mot laget, i stället för senaste 12 matcherna. Väntat värde = betygets takt × grundmodellens minuter
    # (nuvarande roll). Bokförs som p_betyg / p_betyg_ra och utvärderas i nba_eval – styr inte LIVE.
    rmodels: dict[str, dict] = {}
    if settings.get("nba_ratings_shadow", True):
        try:
            rm = NbaModel(nm.c, root / "espn_nba", n_games=settings.get("nba_ratings_games", 82),
                          half_life=settings.get("nba_ratings_half_life", 25.0),
                          prior_minutes=settings.get("nba_ratings_prior_min", 240.0))
            rm.upgrade_boxes = False
            for mid, (th, ta) in teams.items():
                evd = next(v[0] for v in per.values() if v[0]["id"] == mid)
                r_m = {}
                for t, o in ((th, ta), (ta, th)):
                    if t:
                        rt = rm.team(t.team_id, evd["commence_time"])
                        ro = rm.team(o.team_id, evd["commence_time"]) if o else None
                        if rt:
                            r_m.update(rm.expected(rt, ro, evd["commence_time"], league, SPREADS.get(mid)))
                rmodels[mid] = r_m
            diag.log(f"NBA spelarbetyg (skugga): {sum(len(x) for x in rmodels.values())} spelare, "
                     f"{rm.fetched} nya boxscores")
        except Exception as e:  # noqa: BLE001 – skuggmodellen får aldrig stoppa skanningen
            diag.log(f"NBA spelarbetyg: fel {type(e).__name__}: {e}")
            rmodels = {}
    n_inj = sum(1 for v in nm.injuries().values() if any(s in v for s in ("out", "doubtful")))
    diag.log(f"NBA-modell: {n_found} matcher hos ESPN, {sum(len(m) for m in models.values())} spelare, "
             f"{nm.fetched} nya boxscores, {n_inj} skadade (out/doubtful)")

    # Förpass: nivåavvikelse per marknad – i över-orientering, en observation per spelare/marknad/linje
    # (över- och underraden för samma linje är samma prestation och får inte räknas två gånger).
    gaps: dict[str, list[float]] = {}
    seen_gap: set = set()
    pairs = []
    for r in rows:
        c = r.row.decision.cand
        m = models.get(c.match_id)
        if not m or any("flyttad" in x for x in r.row.decision.reasons):
            continue
        k = match_model_player(m, c.player_id)
        if not k or c.market not in m[k]:
            continue
        mu = m[k][c.market]
        p_mod_over = min(max(nb_over(mu, c.line, NB_R.get(c.market, 15)), 0.01), 0.99)
        p_mkt_over = c.p if c.best.side != "under" else 1.0 - c.p
        pairs.append((r, p_mod_over, p_mkt_over, mu, m[k].get("_g")))
        gk = (c.match_id, c.player_id, c.market, c.line)
        if 0.15 <= p_mkt_over <= 0.85 and gk not in seen_gap:
            seen_gap.add(gk)
            gaps.setdefault(c.market, []).append(logit(p_mod_over) - logit(p_mkt_over))
    off = {}
    for mk, g in gaps.items():
        if len(g) >= 20:
            g = sorted(g)
            cut = len(g) // 5
            core = g[cut:len(g) - cut] or g
            off[mk] = max(-0.7, min(0.7, sum(core) / len(core)))
    diag.log("NBA-modell nivåavvikelse (dras bort): " + ", ".join(f"{k} {v:+.2f}" for k, v in sorted(off.items())))
    # Samma nivåkalibrering för faktormodellen (egen per marknad), på dess egen minutfördelning.
    from .nba_minutes import load_stack, nb_over_minutes, r_conditional, stack_p
    cv2_f = [(e["_min_sd"] / e["_min"]) ** 2 for m in fmodels.values() for e in m.values()
             if e.get("_min", 0) >= 10 and e.get("_min_sd")]
    mean_cv2_f = sum(cv2_f) / len(cv2_f) if cv2_f else 0.0
    f_over: dict[int, float] = {}
    gaps_f: dict[str, list[float]] = {}
    seen_f: set = set()
    for i, (r, _pmo, p_mkt_over, _mu, _g) in enumerate(pairs):
        c = r.row.decision.cand
        fmm = fmodels.get(c.match_id) or {}
        k = match_model_player(fmm, c.player_id) if fmm else None
        if not k or c.market not in fmm[k] or not fmm[k].get("_min"):
            continue
        e = fmm[k]
        try:
            pf = nb_over_minutes(e[c.market] / e["_min"], e["_min_bo"], e.get("_min_sd", 0.0), c.line,
                                 r_conditional(NB_R.get(c.market, 15), mean_cv2_f))
        except (ValueError, ZeroDivisionError):
            continue
        f_over[i] = pf = min(max(pf, 0.01), 0.99)
        gk = (c.match_id, c.player_id, c.market, c.line)
        if 0.15 <= p_mkt_over <= 0.85 and gk not in seen_f:
            seen_f.add(gk)
            gaps_f.setdefault(c.market, []).append(logit(pf) - logit(p_mkt_over))
    off_f = {}
    for mk, g in gaps_f.items():
        if len(g) >= 20:
            g = sorted(g)
            cut = len(g) // 5
            core = g[cut:len(g) - cut] or g
            off_f[mk] = max(-0.7, min(0.7, sum(core) / len(core)))
    diag.log("NBA faktormodell nivåavvikelse: " + (", ".join(f"{k} {v:+.2f}" for k, v in sorted(off_f.items())) or "–"))
    w0 = settings.get("nba_model_weight", 0.075)
    # Skugga (nba_minutes): minuter som fördelning + utklassning, och inlärd blandning modell/marknad.
    stack = load_stack(root)
    cv2 = [(e["_min_sd"] / e["_min"]) ** 2 for m in models.values() for e in m.values()
           if e.get("_min", 0) >= 10 and e.get("_min_sd")]
    mean_cv2 = sum(cv2) / len(cv2) if cv2 else 0.0
    n_bo = sum(1 for mid in models if SPREADS.get(mid) is not None)
    diag.log(f"NBA minutmodell (skugga): medel cv² {mean_cv2:.3f}, spread från Pinnacle för {n_bo} av {len(models)} matcher; "
             f"stackning: " + (", ".join(f"{k} b_m {v['b_modell']:+.2f} b_k {v['b_marknad']:.2f} (n {v['n']})"
                                         for k, v in sorted(stack.items())) or "ingen skattning än"))
    # Kalibrering (20/11, nba_kalibrering): skattad framåt på ALLA loggade ben, används av den här skanningen.
    from .nba_kalibrering import KalibLog, load as load_kalib, params_for as kalib_params, predict as kalib_predict
    kal = load_kalib(root)
    klog = KalibLog(root)
    evd_by_mid = {v[0]["id"]: v[0] for v in per.values()}
    t_log = time.time()
    out = []
    for i, (r, p_mod_over, p_mkt_over, mu, games) in enumerate(pairs):
        c = r.row.decision.cand
        r.expected = mu
        # Datakvalitet (dq 0,2–1): tunt underlag (få matcher) -> modellen väger mindre, marknaden mer.
        dq = 1.0 if games is None else max(0.2, min(1.0, games / settings.get("nba_dq_full_games", 15)))
        pm_over, p_over, w = coherent_blend(p_mod_over, p_mkt_over, off.get(c.market, 0.0), w0, dq)
        under = c.best.side == "under"
        pm = 1.0 - pm_over if under else pm_over          # modellens sannolikhet för vår sida
        p = 1.0 - p_over if under else p_over             # slutlig sannolikhet för vår sida
        cand = dataclasses.replace(c, p=p)
        d = evaluate(cand, cfg.decision)
        d.reasons.append(f"modell {pm:.0%} (väntat {mu:.1f}), marknad {c.p:.0%}, vikt {w:.2f}, dq {dq:.2f}")
        sr = ScanRow(r.sport, r.match, r.kickoff, Row(d, pm, c.p, w), r.n_groups, mu)
        extra = {"p_stack": None, "p_modell_min": None, "minuter": None, "minuter_sd": None}
        try:
            mk_e = models[c.match_id][match_model_player(models[c.match_id], c.player_id)]
            ps_over = stack_p(stack, c.market, pm_over, p_mkt_over)
            extra["p_stack"] = round(1.0 - ps_over if under else ps_over, 4)
            if mk_e.get("_min"):
                rate = mu / mk_e["_min"]
                r_v = r_conditional(NB_R.get(c.market, 15), mean_cv2)
                pmm = nb_over_minutes(rate, mk_e["_min_bo"], mk_e.get("_min_sd", 0.0), c.line, r_v)
                pmm = min(max(pmm, 0.01), 0.99)
                extra.update(p_modell_min=round(1.0 - pmm if under else pmm, 4),
                             minuter=round(mk_e["_min_bo"], 1), minuter_sd=round(mk_e.get("_min_sd", 0.0), 1))
        except (KeyError, TypeError, ValueError, ZeroDivisionError):
            pass
        extra.update(p_faktorer=None, p_faktorer_ra=None, vantat_faktorer=None,
                     p_betyg=None, p_betyg_ra=None, vantat_betyg=None)
        try:
            rmm = rmodels[c.match_id]
            re_ = rmm[match_model_player(rmm, c.player_id)]
            be = models[c.match_id][match_model_player(models[c.match_id], c.player_id)]
            if re_.get("_min") and be.get("_min_bo"):
                mu_r = re_[c.market] / re_["_min"] * be["_min_bo"]
                pr_over = min(max(nb_over(mu_r, c.line, NB_R.get(c.market, 15)), 0.01), 0.99)
                prm_over, prb_over, _w = coherent_blend(pr_over, p_mkt_over, 0.0, w0, dq)
                extra.update(p_betyg_ra=round(1.0 - prm_over if under else prm_over, 4),
                             p_betyg=round(1.0 - prb_over if under else prb_over, 4),
                             vantat_betyg=round(mu_r, 2))
        except (KeyError, TypeError, ValueError, ZeroDivisionError):
            pass
        # Analyssidan (webben): allt som bokförs + det som bara behövs för att visa (logg, frånvaro). Bokförs inte.
        an = {"p_modell": round(pm, 4), "p_marknad": round(c.p, 4), "p_slutlig": round(p, 4), "vantat": round(mu, 2),
              "nb_r": NB_R.get(c.market, 15), "modell_vikt": round(w, 2), "dq": round(dq, 2), "matcher": games,
              "nivajustering": round(off.get(c.market, 0.0), 2)}
        if i in f_over:
            try:
                fmm = fmodels[c.match_id]
                fe = fmm[match_model_player(fmm, c.player_id)]
                pfm_over, pf_over, _w = coherent_blend(f_over[i], p_mkt_over, off_f.get(c.market, 0.0), w0, dq)
                extra.update(p_faktorer_ra=round(1.0 - pfm_over if under else pfm_over, 4),
                             p_faktorer=round(1.0 - pf_over if under else pf_over, 4),
                             vantat_faktorer=round(fe[c.market], 2), minuter_faktorer=round(fe["_min_bo"], 1),
                             **factor_summary(fe, c.market))
                t = fe["_team"]
                hr = fm.hit_rates(t, match_model_player(t.players, c.player_id) or c.player_id,
                                  c.market, c.line, fe["_opp"], fe["_home"])
                # träffbild för VÅR sida (andel matcher som hade vunnit), heltalslinjer förekommer inte
                extra.update({k: (round(1.0 - v, 3) if under and v is not None and not k.endswith("_n") else v)
                              for k, v in hr.items()})
                pk = match_model_player(t.players, c.player_id) or c.player_id
                an.update(logg=fm.recent(t, pk, c.market), franvaro=fm.absent(t), lag=t.name,
                          mot=fm.abbrevs().get(fe["_opp"] or "", ""), hemma=fe["_home"],
                          minuter_sd_faktorer=round(fe.get("_min_sd", 0.0), 1))
            except (KeyError, TypeError, ValueError, ZeroDivisionError):
                pass
        # Kalibrerad sannolikhet: det modelltestet bokar på. Utan förtjänad modellvikt (M2) på marknaden bokförs
        # inget modelltestspel – raden loggas ändå, så modellen kan förtjäna vikten senare.
        to_over = lambda x: None if x is None else (1.0 - x if under else x)
        pf_over, pb_over = to_over(extra.get("p_faktorer_ra")), to_over(extra.get("p_betyg_ra"))
        p_kal_over, aktiv = kalib_predict(kal, c.market, p_mkt_over, pm_over, pf_over, pb_over)
        p_kal = 1.0 - p_kal_over if under else p_kal_over
        kq = kalib_params(kal, c.market)
        extra.update(p_kalib=round(p_kal, 4), p_blend=round(p, 4), kalib_modell=kq.get("modell", "M0"))
        an.update(p_kalib=round(p_kal, 4), kalib_modell=kq.get("modell", "M0"))
        d = evaluate(dataclasses.replace(c, p=p_kal), cfg.decision)
        d.reasons.append(f"kalibrerad {p_kal:.0%} ({kq.get('modell', 'M0')}), modell {pm:.0%} (väntat {mu:.1f}), "
                         f"marknad {c.p:.0%}, blandning {p:.0%}, dq {dq:.2f}")
        if not aktiv:
            d.playable = False
            d.reasons.append("modellen har inte förtjänat vikt på marknaden (kalibreringen) – bara logg")
        sr.row = Row(d, pm, c.p, w)
        evd = evd_by_mid.get(c.match_id)
        if evd is not None:
            klog.upsert({"mid": c.match_id, "pid": c.player_id, "spelare": c.player_name, "hemma": evd["home_team"],
                         "borta": evd["away_team"], "match": r.match, "avspark": evd["commence_time"], "mk": c.market,
                         "ln": c.line, "pm": pm_over, "pk": p_mkt_over, "pf": pf_over, "pb": pb_over, "dq": dq}, t_log)
        sr.extra = extra
        sr.analys = {**extra, **an}
        out.append(sr)
    try:
        klog.save()
    except OSError as e:
        diag.log(f"NBA kalibreringslogg: kunde inte spara ({e})")
    n_play = sum(1 for x in out if x.row.decision.playable and x.row.decision.show)
    diag.log(f"NBA-modelltest: {n_play} spelbara enligt den kalibrerade modellen av {len(out)} ben med modell "
             f"({len(klog.rows)} rader i kalibreringsloggen)")
    return out
