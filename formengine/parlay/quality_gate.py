"""Per-ben-trösklar: ett ben måste klara detta för att vara parlay-kandidat."""
from __future__ import annotations

from ..schema import Leg

DEFAULT_MIN_HIT_RATE = 0.55
DEFAULT_MIN_SAMPLE_SIZE = 8


def passes_quality_gate(leg: Leg, *, min_hit_rate: float = DEFAULT_MIN_HIT_RATE,
                         min_sample_size: int = DEFAULT_MIN_SAMPLE_SIZE) -> bool:
    if not leg.qualifies:
        return False
    if leg.sample_size < min_sample_size:
        return False
    if leg.hit_rate < min_hit_rate:
        return False
    return True


def filter_qualifying(legs: list[Leg], **thresholds) -> list[Leg]:
    return [leg for leg in legs if passes_quality_gate(leg, **thresholds)]
