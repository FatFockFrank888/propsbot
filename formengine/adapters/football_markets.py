"""Kambi criterion-label -> fotbollsmarknad + eventuell fast linje.

Porterad ur propsbot/sources/props_text.py:market_from_label - ren
textmatchning, ingen CLV-koppling. Fotbollsprops på Kambi är ofta
tröskel-marknader ("To have 2+ shots", "To score") med EN utfallsrad per
spelare och ingen egen `line` i outcome:et - linjen ligger inbäddad i
labeln i stället. Se `KambiAdapter._outcome_line` för hur det kombineras
med linjer som ÄR satta på outcome-nivå.
"""
from __future__ import annotations

import re

EXCLUDE_WORDS = ("first", "last", "team", "header", "outside", "inside", "hat", "brace",
                 "half", "minute", "card", "foul", "tackle", "save", "pass", "offside",
                 "corner", "combined", "both", "and ", "headed", "penalt", "own goal", "exactly", " or ",
                 "same", "match", "total goals", "both teams", "draw", "winner", "handicap",
                 "clean sheet", "win to nil", "odd", "even", "correct score", "most")

MARKETS = ("shots", "shots_on_target", "goal", "assist", "fouls")


def market_for_label(label: str) -> tuple[str, float | None] | None:
    """'Player's shots on target' -> ('shots_on_target', None)
    'To have 2+ shots' -> ('shots', 1.5). None för marknader vi inte stödjer
    (första/sista målskytt, halvlek, nick, kort, kombinationer m.m.)."""
    s = label.lower()
    if "foul" in s and ("conceded" in s or "committed" in s) and not any(
            w in s for w in ("half", "minute", "team", "most", "total", "and ", " or ")):
        m = re.search(r"(\d+)\s*\+", s) or re.search(r"at least (\d+)", s)
        return "fouls", (int(m.group(1)) - 0.5 if m else None)
    if "card" in s or "booked" in s:
        return None
    if any(w in s for w in EXCLUDE_WORDS):
        return None
    if re.search(r"\d{1,2}:\d{2}", s):
        return None
    line = None
    m = (re.search(r"(\d+)\s*\+", s) or re.search(r"(\d+) or more", s)
         or re.search(r"at least (\d+)", s))
    if m:
        line = int(m.group(1)) - 0.5
    if "on target" in s:
        return "shots_on_target", line
    if "shot" in s:
        return "shots", line
    if "assist" in s:
        return "assist", line
    if "score" in s or "goal" in s:
        return "goal", line if line is not None else 0.5
    return None
