"""Låg fractional Kelly per enskilt ben (singel) - huvudläget efter
användarens beslut 2026-11-28: singlar är lättare att utvärdera var för sig
och användaren bygger själv ihop en parlay hos sitt bolag om hen vill,
istället för att motorn gissar en fast kombination (se docs/PLAN.md)."""
from __future__ import annotations

from dataclasses import dataclass

from ..schema import Book, Leg
from .kelly import DEFAULT_CONFIG, StakingConfig, cap_daily_exposure, stake_fraction


@dataclass(frozen=True)
class StakedLeg:
    leg: Leg
    book: Book
    odds: float
    stake_fraction: float
    stake_amount: float


def _best_odds(leg: Leg) -> tuple[Book, float] | None:
    odds = leg.prop.best_odds()
    return (odds.book, odds.price) if odds else None


def stake_legs(legs: list[Leg], bankroll: float,
               config: StakingConfig = DEFAULT_CONFIG) -> list[StakedLeg]:
    """Hoppar över ben utan odds. Dagstaket delas proportionellt över alla ben
    som faktiskt staplas, precis som för parlayer (staking.parlay_stake)."""
    priced = [(leg, _best_odds(leg)) for leg in legs]
    priced = [(leg, book, price) for leg, bp in priced if bp for book, price in (bp,)]

    fractions = [stake_fraction(leg.model_probability, price, config) for leg, _book, price in priced]
    capped = cap_daily_exposure(fractions, config)
    return [
        StakedLeg(leg=leg, book=book, odds=price, stake_fraction=f, stake_amount=f * bankroll)
        for (leg, book, price), f in zip(priced, capped)
    ]
