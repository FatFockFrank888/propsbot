"""Utvärdering per spärr (från BettMoto, 14/12).

Varje skuggspel i sides-bokföringarna har sparat sina skäl i fältet "stopp" (texten från sides.evaluate).
Här görs skälen om till fasta spärrkoder och resultatet räknas per spärr: går skuggspelen som en spärr
stoppat plus över tid kostar spärren pengar, går de minus skyddar den.
Ett spel med flera skäl räknas under varje spärr det träffades av.
"""
from __future__ import annotations

import json
from pathlib import Path

# (kod, igenkänning i skälstexten, förklaring) – ordningen spelar roll: första träffen per skäl vinner
CODES = [
    ("matchsparr", "matchspärr", "en huvudlinje i matchen hade orimlig edge – hela matchen stoppad"),
    ("prisavvikelse", "ensamt avvikande pris", "bästa Kambi-priset långt över övriga bolag"),
    ("kallor_oense", "källorna oense", "Pinnacle och Smarkets långt isär – datafel"),
    ("smarkets_nej", "Smarkets håller inte med", "edge mot Pinnacle men inte mot börsen"),
    ("alt_utan_huvudlinje", "huvudlinjen saknar värde", "alternativ linje utan värde på huvudlinjen"),
    ("orimlig_edge", "orimlig", "edge över taket – gammal linje eller nyhet"),
    ("svag_referens", "för svag referens", "Pinnacles insatsgräns för låg"),
    ("oddsfall", "har fallit", "oddset har redan fallit – för sent"),
    ("sharp_mot", "sharp money mot", "Pinnacle har rört sig mot oss"),
    ("oddsram", "utanför", "odds utanför oddsramen"),
    ("ett_per_match", "redan ett spel", "ett spel per match – större edge vann"),
    ("utklassning", "utklassningsrisk", "NBA: över på totalen stoppad vid hög utklassningsrisk"),
    ("lag_edge", "edge ", "edge under golvet"),
    ("vantar", "väntar", "väntar på startelvor"),
]
EXPLAIN = {k: e for k, _p, e in CODES}
LEDGERS = (("Fotboll", "sides_skugga.json"), ("NBA", "nba_sides_skugga.json"))


def codes_of(stopp: str | None) -> list[str]:
    """'edge 1.2% < 3%; matchspärr: …' -> ['lag_edge', 'matchsparr'] (unika, i textens ordning)."""
    out: list[str] = []
    for part in (stopp or "").split("; "):
        part = part.strip()
        if not part or part.startswith("sharp money med"):
            continue
        code = next((k for k, pat, _e in CODES if pat in part), "ovrigt")
        if code not in out:
            out.append(code)
    return out


def _load(f: Path) -> list[dict]:
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    return d.get("bets", []) if isinstance(d, dict) else d if isinstance(d, list) else []


def report(root: Path) -> list[dict]:
    """En rad per (sport, spärr): avgjorda, vunna, flat ROI (1 enhet per spel), snitt-CLV, slog stängningen."""
    agg: dict = {}
    for sport, fname in LEDGERS:
        for b in _load(root / fname):
            for code in codes_of(b.get("stopp")):
                r = agg.setdefault((sport, code), {"sport": sport, "sparr": code, "spel": 0, "avgjorda": 0,
                                                   "vunna": 0, "res": 0.0, "clv": [], "open": 0})
                r["spel"] += 1
                st = b.get("status")
                if st in ("vunnen", "förlorad", "push"):
                    ins, res = b.get("insats_pct") or 0, b.get("resultat_enheter")
                    if ins > 0 and res is not None:
                        r["avgjorda"] += 1
                        r["vunna"] += st == "vunnen"
                        r["res"] += res / ins            # flat 1 enhet per spel
                    o, c = b.get("odds"), b.get("stangning")
                    if o and c:
                        r["clv"].append(o / c - 1)
                elif st == "öppen":
                    r["open"] += 1
    rows = []
    for (sport, code), r in sorted(agg.items(), key=lambda kv: (kv[0][0], -kv[1]["avgjorda"])):
        n, clv = r["avgjorda"], r["clv"]
        rows.append({"Sport": sport, "Spärr": code, "Förklaring": EXPLAIN.get(code, "övrigt skäl"),
                     "Skuggspel": r["spel"], "Öppna": r["open"], "Avgjorda": n, "Vunna": r["vunna"],
                     "Resultat (u, flat)": round(r["res"], 2), "ROI %": round(100 * r["res"] / n, 1) if n else "",
                     "Snitt-CLV %": round(100 * sum(clv) / len(clv), 2) if clv else "",
                     "Slog stängning %": round(100 * sum(x > 0 for x in clv) / len(clv), 1) if clv else ""})
    return rows
