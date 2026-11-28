"""Läser formengine-staking-parametrar ur settings.json (enda sanningen, CLAUDE.md).

Nycklarna har prefix `formengine_` för att följa samma platta
namngivningskonvention som övriga settings.json (nba_*, tier_*, sides_*).
Saknade nycklar faller tillbaka på StakingConfig-defaults, så motorn
funkar innan settings.json uppdaterats.
"""
from __future__ import annotations

from .kelly import StakingConfig

_KEYS = {
    "kelly_fraction": "formengine_kelly_fraction",
    "max_stake_fraction_per_parlay": "formengine_max_stake_fraction_per_parlay",
    "max_daily_exposure_fraction": "formengine_max_daily_exposure_fraction",
}


def load_staking_config(settings: dict) -> StakingConfig:
    defaults = StakingConfig()
    kwargs = {}
    for field, key in _KEYS.items():
        if key in settings:
            kwargs[field] = float(settings[key])
        else:
            kwargs[field] = getattr(defaults, field)
    return StakingConfig(**kwargs)
