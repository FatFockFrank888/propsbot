"""Läsbara meddelanden utan CLV-/edge-språk."""
from __future__ import annotations

from ..schema import Leg
from ..staking.leg_stake import StakedLeg
from ..staking.parlay_stake import StakedParlay


def format_leg(leg: Leg) -> str:
    player = leg.prop.player_id or "?"
    status = "KVALIFICERAD" if leg.qualifies else "AVSLAGEN"
    lines = [
        f"[{status}] {player} {leg.prop.market} {leg.prop.side} {leg.prop.line}",
        f"hit rate {leg.hit_rate:.0%} (n={leg.sample_size})",
        f"modellsannolikhet {leg.model_probability:.0%}",
    ]
    if leg.expected_minutes is not None:
        lines.append(f"väntade minuter {leg.expected_minutes:.1f}")
    lines.append(f"skadestatus {leg.injury_status.value}")
    lines.extend(f"- {flag.detail}" for flag in leg.signal_flags)
    return "\n".join(lines)


def format_staked_leg(staked: StakedLeg) -> str:
    leg = staked.leg
    lines = [
        f"SINGEL: {leg.prop.player_id} {leg.prop.market} {leg.prop.side} {leg.prop.line}",
        f"Hit rate: {leg.hit_rate:.0%} (n={leg.sample_size})  ·  Modellsannolikhet: {leg.model_probability:.0%}",
        f"Odds: {staked.odds:.2f} ({staked.book.value})",
        f"Föreslagen insats: {staked.stake_amount:.0f} ({staked.stake_fraction:.2%} av bankroll)",
    ]
    lines.extend(f"- {flag.detail}" for flag in leg.signal_flags)
    return "\n".join(lines)


def format_staked_parlay(staked: StakedParlay) -> str:
    parlay = staked.parlay
    lines = [f"PARLAY ({parlay.size} ben)"]
    lines.extend(
        f"  {leg.prop.player_id} {leg.prop.market} {leg.prop.side} {leg.prop.line}"
        for leg in parlay.legs
    )
    lines.append(f"Kombinerad sannolikhet: {parlay.combined_probability:.1%}")
    lines.append(f"Kombinerade odds: {parlay.combined_decimal_odds:.2f}")
    lines.append(
        f"Föreslagen insats: {staked.stake_amount:.0f} ({staked.stake_fraction:.2%} av bankroll)"
    )
    return "\n".join(lines)
