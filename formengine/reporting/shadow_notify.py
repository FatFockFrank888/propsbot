"""[SHADOW]-märkta meddelanden. Skickar bara via en explicit injicerad
`sender` - den här modulen anropar aldrig propsbot/notify.py eller något
riktigt Telegram/ntfy-API. Under shadow-perioden ska `sender` vara en
funktion som skriver till en tydligt separat dry-run-kanal, inte de
skarpa chattarna i settings.json.
"""
from __future__ import annotations

from collections.abc import Callable

from ..staking.leg_stake import StakedLeg
from ..staking.parlay_stake import StakedParlay
from .format import format_staked_leg, format_staked_parlay

Sender = Callable[[str], None]

SHADOW_PREFIX = "[SHADOW] "


def notify_staked_leg(staked: StakedLeg, sender: Sender) -> str:
    message = SHADOW_PREFIX + format_staked_leg(staked)
    sender(message)
    return message


def notify_staked_parlay(staked: StakedParlay, sender: Sender) -> str:
    message = SHADOW_PREFIX + format_staked_parlay(staked)
    sender(message)
    return message
