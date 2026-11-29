"""Fotboll: förväntad aktionstakt (mål/skott/passningar) justerad för matchbild och trupp.

Över-sannolikheten själv kommer från `count_stats` (Poisson/NB). Den här
modulen äger bara den fotbollsspecifika kontextjusteringen av spelarens
takt per 90 minuter: motståndarens medgivna takt, hemma/borta, och
förväntad speltid (skador/startchans).
"""
from __future__ import annotations

from .count_stats import nb_over, poisson_over

__all__ = ["expected_playing_minutes", "adjusted_rate", "over_probability"]

MINUTES_PER_MATCH = 90.0


def expected_playing_minutes(recent_minutes: list[float], start_probability: float) -> float:
    """Baseline minuter × sannolikhet att starta/spela alls (0..1, från lineup/skadestatus)."""
    if not recent_minutes:
        baseline = 0.0
    else:
        baseline = sum(recent_minutes) / len(recent_minutes)
    return baseline * max(0.0, min(1.0, start_probability))


def adjusted_rate(base_rate_per_90: float, expected_minutes: float,
                   opponent_factor: float = 1.0, home_factor: float = 1.0) -> float:
    """Väntat antal i matchen: takt/90 x speltid x kontextfaktorer.

    `opponent_factor` > 1 = motståndaren medger mer än ligasnittet för denna stat.
    `home_factor` speglar hemma/borta-skillnad för statten (1.0 = ingen effekt).
    """
    return base_rate_per_90 * (expected_minutes / MINUTES_PER_MATCH) * opponent_factor * home_factor


def over_probability(mu: float, line: float, nb_shape: float | None = None) -> float:
    if nb_shape is not None:
        return nb_over(mu, line, nb_shape)
    return poisson_over(mu, line)
