"""Över-sannolikhet för räknebara statistik (mål, skott, passningar...).

Porterat ur propsbot/player_model.py (poisson_over/nb_over) - ren
sannolikhetsmatte (Poisson- resp. negativ-binomial-fördelning), ingen
marknads- eller CLV-koppling. Delas av football.py och hockey.py.
"""
from __future__ import annotations

import math


def poisson_over(mu: float, line: float) -> float:
    k = int(math.floor(line))
    return max(0.0, 1.0 - sum(math.exp(-mu) * mu ** i / math.factorial(i) for i in range(k + 1)))


def nb_over(mu: float, line: float, shape: float) -> float:
    """Negativ binomial (Poisson-gamma) med medel `mu` och form `shape`."""
    r = shape
    p = r / (r + mu)
    k = int(math.floor(line))
    cdf = 0.0
    for i in range(k + 1):
        cdf += math.exp(math.lgamma(i + r) - math.lgamma(r) - math.lgamma(i + 1)
                        + r * math.log(p) + i * math.log(1 - p))
    return max(0.0, 1.0 - cdf)
