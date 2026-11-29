"""Kambi criterion-label -> NHL-marknad.

** OVERIFIERAD **: NHL togs bort ur repot 12/11 (för hög marginal mot
Kambi) innan denna ombyggnad började, så det finns ingen lokal
referenskod att bekräfta etikett-formatet mot (till skillnad från
nba_markets.py/football_markets.py). Antagandet nedan - att NHL:s
spelarprops på Kambi använder samma explicita over/under-par som NBA
("Points"/"Goals"/"Assists"/"Shots on Goal") - bygger på allmänt kända
Kambi/ESPN-konventioner, inte på verifierad data. Måste stämmas av mot
ett riktigt NHL-event (`betoffer/event/{id}.json` hos Paf/Svenska
Spel/ATG) innan den används i en skarp eller shadow-körning.
"""
from __future__ import annotations

EXCLUDE = ("period", "1st", "2nd", "3rd", "first", "last", "team", "most",
           "race", "odd", "even", "milestone", "exact", "both")

MARKETS = ("points", "goals", "assists", "shots_on_goal")


def market_for_label(label: str) -> tuple[str, None] | None:
    """Samma returform som nba_markets/football_markets:
    `(marknad, fast_linje) | None`. `fast_linje` är alltid None här -
    antagandet är att NHL, liksom NBA, anger linjen på outcome-nivå."""
    s = label.lower()
    if any(w in s for w in EXCLUDE):
        return None
    if "shot" in s:
        return "shots_on_goal", None
    if "goal" in s and "assist" not in s:
        return "goals", None
    if "assist" in s:
        return "assists", None
    if "point" in s:
        return "points", None
    return None
