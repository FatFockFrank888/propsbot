"""Låg fractional Kelly med hårda tak.

Ingen CLV/edge-term. Insatsen bygger enbart på motorns egen
statistiskt skattade sannolikhet (`Leg.model_probability` / parlayens
kombinerade sannolikhet) och de odds som faktiskt erbjuds.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class StakingConfig:
    kelly_fraction: float = 0.15
    max_stake_fraction_per_parlay: float = 0.02
    max_daily_exposure_fraction: float = 0.06

    def __post_init__(self) -> None:
        if not (0.0 < self.kelly_fraction <= 1.0):
            raise ValueError("kelly_fraction måste vara i (0, 1]")
        if not (0.0 < self.max_stake_fraction_per_parlay <= 1.0):
            raise ValueError("max_stake_fraction_per_parlay måste vara i (0, 1]")
        if self.max_daily_exposure_fraction < self.max_stake_fraction_per_parlay:
            raise ValueError("dagligt tak kan inte vara mindre än per-parlay-taket")


DEFAULT_CONFIG = StakingConfig()


def full_kelly_fraction(probability: float, decimal_odds: float) -> float:
    """f* = p - (1-p)/b, b = decimal_odds - 1. Negativt EV ger 0, aldrig negativ insats."""
    if not (0.0 < probability < 1.0):
        raise ValueError("probability måste vara i (0, 1)")
    if decimal_odds <= 1.0:
        raise ValueError("decimal_odds måste vara > 1")
    b = decimal_odds - 1.0
    q = 1.0 - probability
    return max(0.0, probability - q / b)


def stake_fraction(probability: float, decimal_odds: float,
                    config: StakingConfig = DEFAULT_CONFIG) -> float:
    """Andel av bankroll att satsa: fractional Kelly, klämt mot hårt per-parlay-tak."""
    full = full_kelly_fraction(probability, decimal_odds)
    return min(full * config.kelly_fraction, config.max_stake_fraction_per_parlay)


def cap_daily_exposure(stake_fractions: list[float],
                        config: StakingConfig = DEFAULT_CONFIG) -> list[float]:
    """Skalar alla insatser proportionellt ner om summan överskrider dagstaket."""
    total = sum(stake_fractions)
    if total <= config.max_daily_exposure_fraction or total <= 0:
        return list(stake_fractions)
    scale = config.max_daily_exposure_fraction / total
    return [s * scale for s in stake_fractions]
