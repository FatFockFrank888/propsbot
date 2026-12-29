"""Engångsåterställning av bokföringen som skrevs över 2026-12-15 00:36 UTC.

    python tools/aterstall_1512.py <gammal katalog> <läge>

Slår ihop det gamla läget (datagrenens commit d9a625657) med det nuvarande. Inget nuvarande spel tas bort, utom när
samma spel bokats två gånger: då gäller den första bokningen, som boten sedan rättar själv.
Körs en gång: aterstalld_1512.txt i läget markerar att det är gjort.
"""
import gzip
import json
import sys
from pathlib import Path

LISTOR = ("nba_live.json", "nba_bokforing_v2.json", "nba_skugga_v2.json", "nba_sides_spel.json", "nba_sides_skugga.json",
          "bokforing_skugga_v4.json", "sides_spel.json", "sides_skugga.json", "nba_modelltest.json",
          "bokforing_spelarprops_test.json")
MARK = "aterstalld_1512.txt"


def las(p: Path):
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix == ".gz" else p.read_text(encoding="utf-8"))


def slå_ihop(gamla: list, nya: list, nyckel) -> list:
    """Gamla först, sedan nya som inte redan finns. Löpnumren (id) på de nya fortsätter efter de gamla."""
    finns = {nyckel(b) for b in gamla}
    ut = list(gamla)
    for b in nya:
        if nyckel(b) not in finns:
            ut.append({**b, "id": len(ut) + 1} if "id" in b else b)
    return ut


def aterstall(gammal: Path, lage: Path) -> dict:
    """Räknar fram allt först och skriver sist, så att ett fel inte lämnar ett halvt läge."""
    ut, antal = {}, {}
    for f in LISTOR:
        o, n = las(gammal / f), las(lage / f)
        ut[f] = slå_ihop(o, n, lambda b: b["key"])
        antal[f] = (len(o), len(n), len(ut[f]))
    o, n = las(gammal / "tiers.json"), las(lage / "tiers.json")
    ut["tiers.json"] = {"bets": slå_ihop(o["bets"], n["bets"], lambda b: b["ident"]),
                        "sedda": sorted(set(o["sedda"]) | set(n["sedda"]))}
    antal["tiers.json"] = (len(o["bets"]), len(n["bets"]), len(ut["tiers.json"]["bets"]))
    o, n = las(gammal / "mina_spel.json"), las(lage / "mina_spel.json")
    ut["mina_spel.json"] = {**n, "spel": {**n["spel"], **o["spel"]},
                            "sedda": list(dict.fromkeys(o["sedda"] + n["sedda"]))}
    antal["mina_spel.json"] = (len(o["spel"]), len(n["spel"]), len(ut["mina_spel.json"]["spel"]))
    o, n = las(gammal / "benlogg_avgjorda.json"), las(lage / "benlogg_avgjorda.json")
    if o["cols"] != n["cols"]:
        raise ValueError("benlogg_avgjorda.json: kolumnerna skiljer sig")
    ut["benlogg_avgjorda.json"] = {**n, "rows": o["rows"] + [r for r in n["rows"] if r not in o["rows"]]}
    antal["benlogg_avgjorda.json"] = (len(o["rows"]), len(n["rows"]), len(ut["benlogg_avgjorda.json"]["rows"]))
    for f, d in ut.items():
        (lage / f).write_text(json.dumps(d, ensure_ascii=False, allow_nan=False), encoding="utf-8")
    (lage / MARK).write_text("klar\n", encoding="utf-8")
    return antal


if __name__ == "__main__":
    lage = Path(sys.argv[2])
    if (lage / MARK).exists():
        print("Redan återställt")
    else:
        for f, (a, b, c) in aterstall(Path(sys.argv[1]), lage).items():
            print(f"{f}: {a} gamla + {b} nya -> {c}")
