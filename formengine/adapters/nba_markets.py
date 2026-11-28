"""Kambi criterion-label -> NBA-marknadssträng.

Exkluderar kvarts-/halvtidslinjer, lagmarknader och andra kombinationer vi
inte stödjer än. Reimplementerad ren textmatchning (ingen CLV-koppling) -
se docs/PLAN.md Fas 1.
"""
from __future__ import annotations

import re

EXCLUDE = ("quarter", "half", "1st", "2nd", "3rd", "4th", "first", "double", "triple",
           "turnover", "most", "team", "race", "odd", "even", "milestone",
           "highest", "lowest", "exact", "both")

MARKETS = ("points", "rebounds", "assists", "threes", "steals", "blocks", "pra", "pr", "ra", "pa")


def market_for_label(label: str) -> str | None:
    s = label.lower()
    if any(w in s for w in EXCLUDE):
        return None
    if re.search(r"points?,? rebounds?,? (and|&|\+) assists?|\bpra\b", s):
        return "pra"
    if re.search(r"points?\s*(and|&|\+)\s*rebounds?|\bp\+r\b", s):
        return "pr"
    if re.search(r"rebounds?\s*(and|&|\+)\s*assists?|\br\+a\b", s):
        return "ra"
    if re.search(r"points?\s*(and|&|\+)\s*assists?|\bp\+a\b", s):
        return "pa"
    if re.search(r"\+|&| and ", s):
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
