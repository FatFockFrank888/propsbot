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

from ..adapters.names import name_key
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


def evaluate_candidate_legs(games: list[Game], props_provider: PropsProvider,
                             logs_provider: LogsProvider, injury_provider: InjuryProvider,
                             minutes_provider: MinutesProvider,
                             shadow_logger: ShadowLogger | None = None) -> list[Leg]:
    """`prop.player_id` är redan `name_key(spelarnamn)` (adapters.names, satt av
    varje odds-adapter). Skadestatus-dicten nyckeln är också name_key (satt av
    EspnAdapter.injuries) - båda MÅSTE använda exakt samma normalisering
    (accenter, "Efternamn, Förnamn") för att matcha, annars missas t.ex.
    Dončić/Jokić tyst. Ett eget, enklare namn-stripp här hade varit precis det
    slags bugg - därför återanvänds adapters.names.name_key rakt av.

    Loggar varje ben DIREKT när det utvärderas (om `shadow_logger` ges) - inte
    efter att hela listan är klar - så en krasch senare i en match (t.ex. ett
    bolags nätverksfel) inte tappar bort redan utvärderade ben för tidigare
    matcher i samma körning."""
    injuries = injury_provider()
    legs: list[Leg] = []
    for game in games:
        for prop in props_provider(game):
            if prop.player_id is None:
                continue
            logs = logs_provider(prop.player_id, prop.market)
            status, _comment = injuries.get(name_key(prop.player_id), (InjuryStatus.AVAILABLE, ""))
            expected_minutes = minutes_provider(prop)
            leg = evaluate_leg(prop, logs, status, expected_minutes)
            legs.append(leg)
            if shadow_logger is not None:
                shadow_logger.log_leg(leg)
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
    legs = evaluate_candidate_legs(games, props_provider, logs_provider, injury_provider,
                                    minutes_provider, shadow_logger=shadow_logger)

    qualifying_count = sum(1 for leg in legs if leg.qualifies)
    if qualifying_count < 2:
        return []

    parlays: list[Parlay] = build_parlays(legs, sizes=parlay_sizes)
    staked = stake_parlays(parlays, bankroll=bankroll, config=staking_config)
    for s in staked:
        shadow_logger.log_parlay(s)
        notify_staked_parlay(s, shadow_sender)
    return staked
