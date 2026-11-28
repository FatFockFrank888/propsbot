"""Stabilitetsfilter: stickprovskrav och variansfilter.

Ett ben ska inte kvalificera sig på en extrem outlier-serie eller för
få matcher. Ren beskrivande statistik, inget marknadsberoende.
"""
from __future__ import annotations

import statistics

from ..schema import SignalFlag

MIN_SAMPLE_SIZE = 8
MAX_COEFFICIENT_OF_VARIATION = 0.65  # std/medel - höga värden = extremt ojämn serie


def coefficient_of_variation(values: list[float]) -> float | None:
    if len(values) < 2:
        return None
    mean = statistics.fmean(values)
    if mean == 0:
        return None
    return statistics.pstdev(values) / mean


def assess_stability(values: list[float], min_n: int = MIN_SAMPLE_SIZE,
                      max_cv: float = MAX_COEFFICIENT_OF_VARIATION) -> tuple[bool, list[SignalFlag]]:
    """(stabil?, signalflaggor). `values` = spelarens historiska rader för statten (ej push-filtrerat)."""
    flags: list[SignalFlag] = []
    n = len(values)
    if n < min_n:
        flags.append(SignalFlag(code="low_sample_size", detail=f"bara {n} matcher (kräver {min_n})"))
        return False, flags

    cv = coefficient_of_variation(values)
    if cv is not None and cv > max_cv:
        flags.append(SignalFlag(code="high_variance",
                                 detail=f"variationskoefficient {cv:.2f} > {max_cv:.2f}"))
        return False, flags

    flags.append(SignalFlag(code="stable_sample", detail=f"{n} matcher, cv={cv:.2f}" if cv else f"{n} matcher"))
    return True, flags
