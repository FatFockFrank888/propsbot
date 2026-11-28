"""Skade-/tillgänglighetsstatus -> rotationspåverkan.

Ren taxonomi och gating. Den faktiska minutomfördelningen när en
lagkamrat saknas/återvänder görs av `formengine.stats.minutes`.
"""
from __future__ import annotations

from ..schema import InjuryStatus, SignalFlag

# Hur troligt det är att spelaren faktiskt spelar, fallande.
_PLAY_LIKELIHOOD = {
    InjuryStatus.OUT: 0.0,
    InjuryStatus.DOUBTFUL: 0.25,
    InjuryStatus.QUESTIONABLE: 0.5,
    InjuryStatus.PROBABLE: 0.85,
    InjuryStatus.AVAILABLE: 1.0,
}


def play_likelihood(status: InjuryStatus) -> float:
    return _PLAY_LIKELIHOOD[status]


def blocks_leg(status: InjuryStatus) -> bool:
    """OUT diskvalificerar alltid ett ben - se också Leg.qualifies i schema.py."""
    return status is InjuryStatus.OUT


def signal_flag_for_status(status: InjuryStatus, player_name: str) -> SignalFlag | None:
    if status is InjuryStatus.AVAILABLE:
        return None
    return SignalFlag(code=f"injury_{status.value}",
                       detail=f"{player_name}: {status.value} (spelsannolikhet ~{play_likelihood(status):.0%})")


def teammates_newly_out(previous: dict[str, InjuryStatus], current: dict[str, InjuryStatus]) -> set[str]:
    """Spelare som gått från tillgänglig/okänd till OUT sedan senaste avläsningen -
    triggar minutomfördelning till kvarvarande spelare på samma lag/position."""
    return {pid for pid, status in current.items()
            if status is InjuryStatus.OUT and previous.get(pid) is not InjuryStatus.OUT}


def teammates_newly_returned(previous: dict[str, InjuryStatus], current: dict[str, InjuryStatus]) -> set[str]:
    """Spelare som gått från OUT till tillgänglig - minskar andras minuter igen."""
    return {pid for pid, status in current.items()
            if status is not InjuryStatus.OUT and previous.get(pid) is InjuryStatus.OUT}
