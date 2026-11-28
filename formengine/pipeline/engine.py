"""Orkestrering: adapters -> stats -> parlay -> staking -> shadow-rapportering.

Rena, injicerade beroenden (inga konkreta HTTP-anrop eller riktiga
notiser här) så att hela cykeln går att köra och testa deterministiskt.
Detta är den mekanism som Fas 6 kopplar in i `bevaka.yml` - men den
kopplingen, och borttaget av de gamla CLV-modulerna, görs först efter en
genomförd shadow-period och användarens godkännande (se docs/PLAN.md).
Historiska gamelogs (`logs_provider`) har i dagsläget ingen riktig
ESPN-adapter än (kvarstår från Fas 1) - detta är enbart orkestreringen.
"""
from __future__ import annotations

from collections.abc import Callable

from ..parlay.builder import ALLOWED_SIZES, Parlay, build_parlays
from ..reporting.shadow_log import ShadowLogger
from ..reporting.shadow_notify import Sender, notify_staked_parlay
from ..schema import Game, GameLog, InjuryStatus, Leg, PropLine
from ..staking.kelly import DEFAULT_CONFIG, StakingConfig
from ..staking.parlay_stake import StakedParlay, stake_parlays
from ..stats.evaluate import evaluate_leg

GamesProvider = Callable[[], list[Game]]
PropsProvider = Callable[[Game], list[PropLine]]
LogsProvider = Callable[[str, str], list[GameLog]]  # (player_id, market) -> historik
InjuryProvider = Callable[[], dict[str, tuple[InjuryStatus, str]]]
MinutesProvider = Callable[[PropLine], float | None]


def _name_key(player_id: str) -> str:
    return "".join(ch for ch in player_id.lower() if ch.isalnum())


def evaluate_candidate_legs(games: list[Game], props_provider: PropsProvider,
                             logs_provider: LogsProvider, injury_provider: InjuryProvider,
                             minutes_provider: MinutesProvider) -> list[Leg]:
    injuries = injury_provider()
    legs: list[Leg] = []
    for game in games:
        for prop in props_provider(game):
            if prop.player_id is None:
                continue
            logs = logs_provider(prop.player_id, prop.market)
            status, _comment = injuries.get(_name_key(prop.player_id), (InjuryStatus.AVAILABLE, ""))
            expected_minutes = minutes_provider(prop)
            legs.append(evaluate_leg(prop, logs, status, expected_minutes))
    return legs


def run_shadow_cycle(*, games_provider: GamesProvider, props_provider: PropsProvider,
                      logs_provider: LogsProvider, injury_provider: InjuryProvider,
                      minutes_provider: MinutesProvider, shadow_logger: ShadowLogger,
                      shadow_sender: Sender, bankroll: float,
                      staking_config: StakingConfig = DEFAULT_CONFIG,
                      parlay_sizes: tuple[int, ...] = ALLOWED_SIZES) -> list[StakedParlay]:
    """En full shadow-cykel: utvärderar allt, loggar allt, skickar enbart
    [SHADOW]-märkta meddelanden via den injicerade sendern."""
    games = games_provider()
    legs = evaluate_candidate_legs(games, props_provider, logs_provider, injury_provider, minutes_provider)
    for leg in legs:
        shadow_logger.log_leg(leg)

    qualifying_count = sum(1 for leg in legs if leg.qualifies)
    if qualifying_count < 2:
        return []

    parlays: list[Parlay] = build_parlays(legs, sizes=parlay_sizes)
    staked = stake_parlays(parlays, bankroll=bankroll, config=staking_config)
    for s in staked:
        shadow_logger.log_parlay(s)
        notify_staked_parlay(s, shadow_sender)
    return staked
