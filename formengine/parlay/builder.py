"""Bygger enbart 2-legs och 3-legs parlayer av kvalificerade, okorrelerade ben.

Legen förutsätts komma från olika matcher (korrelationsguarden utesluter
annars samma match/spelare), så den kombinerade sannolikheten räknas som
produkten av varje bens egen, marknadsfria modellsannolikhet.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from itertools import combinations

from ..schema import Book, Leg
from . import correlation, quality_gate

ALLOWED_SIZES = (2, 3)


@dataclass(frozen=True)
class Parlay:
    legs: tuple[Leg, ...]
    combined_probability: float
    combined_decimal_odds: float

    @property
    def size(self) -> int:
        return len(self.legs)


def _best_price(leg: Leg, book: Book | None) -> float | None:
    odds = leg.prop.best_odds(book)
    return odds.price if odds else None


def leg_conviction(leg: Leg) -> float:
    """Hur övertygande benet är på egen hand - avstånd från myntkast (0,5).
    Delas med pipeline/engine.py (rankar singlar på samma sätt)."""
    return abs(leg.model_probability - 0.5)


def build_parlays(legs: list[Leg], *, sizes: tuple[int, ...] = ALLOWED_SIZES,
                   book: Book | None = None, max_legs_considered: int = 30,
                   max_parlays: int = 10, **quality_thresholds) -> list[Parlay]:
    """`max_legs_considered` och `max_parlays` finns för att en hel NBA-omgång
    (hundratals kvalificerade ben) annars ger en kombinatorisk explosion -
    en riktig körning (28/11) gav 585 000 "parlayer" ur 849 ben, vilket även
    gjorde varje enskild insats meningslös (dagstaket delas på alla). Enbart
    de `max_legs_considered` mest övertygande benen (längst från 50/50)
    kombineras, och bara de `max_parlays` bästa (högst förväntat värde)
    returneras - en riktig rekommendationslista, inte varje matematiskt
    giltig kombination."""
    for size in sizes:
        if size not in ALLOWED_SIZES:
            raise ValueError(f"endast 2- eller 3-legs parlayer stöds, fick size={size}")

    qualifying = quality_gate.filter_qualifying(legs, **quality_thresholds)
    qualifying.sort(key=leg_conviction, reverse=True)
    pool = qualifying[:max_legs_considered]

    parlays: list[Parlay] = []
    for size in sizes:
        for combo in combinations(pool, size):
            if correlation.has_any_correlation(combo):
                continue
            prices = [_best_price(leg, book) for leg in combo]
            if any(price is None for price in prices):
                continue
            probability = math.prod(leg.model_probability for leg in combo)
            decimal_odds = math.prod(prices)
            parlays.append(Parlay(legs=combo, combined_probability=probability,
                                   combined_decimal_odds=decimal_odds))

    parlays.sort(key=lambda p: p.combined_probability * p.combined_decimal_odds, reverse=True)
    return parlays[:max_parlays]
