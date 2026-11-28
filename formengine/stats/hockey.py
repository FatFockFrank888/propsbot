"""Hockey (NHL): förväntad aktionstakt (skott/mål/poäng) justerad för istid och matchbild.

Samma princip som football.py men per istid (minuter på isen) istället
för 90-minutersmatcher, och utan hemma/borta-takt som standard (svagare
effekt i hockey, sätts ändå explicit om data finns).
"""
from __future__ import annotations

from .count_stats import nb_over, poisson_over

__all__ = ["expected_ice_time", "adjusted_rate", "over_probability"]


def expected_ice_time(recent_toi_minutes: list[float], play_probability: float) -> float:
    """Baseline istid × sannolikhet att spela (skadestatus/line-up)."""
    baseline = sum(recent_toi_minutes) / len(recent_toi_minutes) if recent_toi_minutes else 0.0
    return baseline * max(0.0, min(1.0, play_probability))


def adjusted_rate(base_rate_per_60: float, expected_ice_time_minutes: float,
                   opponent_factor: float = 1.0, home_factor: float = 1.0) -> float:
    """Väntat antal i matchen: takt/60 x istid x kontextfaktorer."""
    return base_rate_per_60 * (expected_ice_time_minutes / 60.0) * opponent_factor * home_factor


def over_probability(mu: float, line: float, nb_shape: float | None = None) -> float:
    if nb_shape is not None:
        return nb_over(mu, line, nb_shape)
    return poisson_over(mu, line)
