"""Kopplar staking.kelly till parlay.builder.Parlay-objekt."""
from __future__ import annotations

from dataclasses import dataclass

from ..parlay.builder import Parlay
from .kelly import DEFAULT_CONFIG, StakingConfig, cap_daily_exposure, stake_fraction


@dataclass(frozen=True)
class StakedParlay:
    parlay: Parlay
    stake_fraction: float
    stake_amount: float


def stake_parlays(parlays: list[Parlay], bankroll: float,
                   config: StakingConfig = DEFAULT_CONFIG) -> list[StakedParlay]:
    fractions = [
        stake_fraction(p.combined_probability, p.combined_decimal_odds, config)
        for p in parlays
    ]
    capped = cap_daily_exposure(fractions, config)
    return [
        StakedParlay(parlay=p, stake_fraction=f, stake_amount=f * bankroll)
        for p, f in zip(parlays, capped)
    ]
