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


def build_parlays(legs: list[Leg], *, sizes: tuple[int, ...] = ALLOWED_SIZES,
                   book: Book | None = None, **quality_thresholds) -> list[Parlay]:
    for size in sizes:
        if size not in ALLOWED_SIZES:
            raise ValueError(f"endast 2- eller 3-legs parlayer stöds, fick size={size}")

    qualifying = quality_gate.filter_qualifying(legs, **quality_thresholds)
    parlays: list[Parlay] = []
    for size in sizes:
        for combo in combinations(qualifying, size):
            if correlation.has_any_correlation(combo):
                continue
            prices = [_best_price(leg, book) for leg in combo]
            if any(price is None for price in prices):
                continue
            probability = math.prod(leg.model_probability for leg in combo)
            decimal_odds = math.prod(prices)
            parlays.append(Parlay(legs=combo, combined_probability=probability,
                                   combined_decimal_odds=decimal_odds))
    return parlays
