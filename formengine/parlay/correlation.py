"""Korrelationsguard: undvik dubbelräknade/starkt samvarierande ben i samma parlay.

Konservativ heuristik: samma match eller samma spelare mellan två ben
räknas som korrelerat och utesluts, oavsett marknad. Det täcker både
"samma underliggande händelse" (poäng och poäng+returer för samma
spelare) och matchbilds-korrelation (två spelare i samma match).
"""
from __future__ import annotations

from itertools import combinations

from ..schema import Leg


def same_game(a: Leg, b: Leg) -> bool:
    return a.prop.game.id == b.prop.game.id


def shares_player(a: Leg, b: Leg) -> bool:
    return a.prop.player_id is not None and a.prop.player_id == b.prop.player_id


def is_correlated(a: Leg, b: Leg) -> bool:
    return same_game(a, b) or shares_player(a, b)


def has_any_correlation(legs: tuple[Leg, ...]) -> bool:
    return any(is_correlated(a, b) for a, b in combinations(legs, 2))
