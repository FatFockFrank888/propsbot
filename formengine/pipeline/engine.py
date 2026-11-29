"""Orkestrering: adapters -> stats -> staking -> shadow-rapportering.

Rena, injicerade beroenden (inga konkreta HTTP-anrop eller riktiga
notiser här) så att hela cykeln går att köra och testa deterministiskt.
Detta är den mekanism som Fas 6 kopplar in i `bevaka.yml` - men den
kopplingen, och borttaget av de gamla CLV-modulerna, görs först efter en
genomförd shadow-period och användarens godkännande (se docs/PLAN.md).
Historiska gamelogs (`logs_provider`) har i dagsläget ingen riktig
ESPN-adapter än (kvarstår från Fas 1) - detta är enbart orkestreringen.

Beslut 2026-11-28: SINGLAR är huvudläget, inte parlayer - lättare att
utvärdera om modellen faktiskt håller (ett ben, ett utfall), och
användaren bygger själv ihop en parlay hos sitt bolag om hen vill.
Parlaybyggaren (parlay.builder) finns kvar och kan slås på med
`include_parlays=True`, men körs inte längre som standard."""
from __future__ import annotations

from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor

from ..adapters.names import name_key
from ..parlay import quality_gate
from ..parlay.builder import ALLOWED_SIZES, Parlay, build_parlays, leg_conviction
from ..reporting.shadow_log import ShadowLogger
from ..reporting.shadow_notify import Sender, notify_staked_leg, notify_staked_parlay
from ..schema import Game, GameLog, InjuryStatus, Leg, PropLine
from ..staking.kelly import DEFAULT_CONFIG, StakingConfig
from ..staking.leg_stake import StakedLeg, stake_legs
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
                             shadow_logger: ShadowLogger | None = None,
                             max_workers: int = 6) -> list[Leg]:
    """`prop.player_id` är redan `name_key(spelarnamn)` (adapters.names, satt av
    varje odds-adapter). Skadestatus-dicten nyckeln är också name_key (satt av
    EspnAdapter.injuries) - båda MÅSTE använda exakt samma normalisering
    (accenter, "Efternamn, Förnamn") för att matcha, annars missas t.ex.
    Dončić/Jokić tyst. Ett eget, enklare namn-stripp här hade varit precis det
    slags bugg - därför återanvänds adapters.names.name_key rakt av.

    Loggar varje ben DIREKT när det utvärderas (om `shadow_logger` ges) - inte
    efter att hela listan är klar - så en krasch senare i en match (t.ex. ett
    bolags nätverksfel) inte tappar bort redan utvärderade ben för tidigare
    matcher i samma körning.

    `props_provider(game)` görs i en liten trådpool - ren I/O-väntan (nätverk),
    så GIL:en släpper och anropen kan överlappas. Riktig shadow-körning 29/11
    tog >25 min helt sekventiellt för fotboll (Kambi "football/all" = alla
    ligor globalt); JsonClient.get:s egen artighetsgräns (min_interval_s) är
    trådsäker och gäller fortfarande per-process, så det här hamrar INTE
    Kambi/ESPN hårdare - det bara slutar stapla nätverkslatens i onödan."""
    injuries = injury_provider()
    legs: list[Leg] = []
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        all_props = pool.map(props_provider, games)
        for props in all_props:
            for prop in props:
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


def _top_qualifying_singles(legs: list[Leg], max_singles: int, **quality_thresholds) -> list[Leg]:
    """Bugg hittad i riktig körning (28/11): använde bara `leg.qualifies`
    (stabilitet + inte OUT) och missade därmed quality_gate.py:s hit-rate-
    tröskel helt - både över- och undersidan av samma lina (en med
    hit_rate 0,0) kunde då dyka upp bland "rekommenderade singlar" samtidigt.
    quality_gate.filter_qualifying() är samma spärr parlaybyggaren redan
    använder - återanvänds här istället för en egen, svagare variant."""
    qualifying = quality_gate.filter_qualifying(legs, **quality_thresholds)
    qualifying.sort(key=leg_conviction, reverse=True)
    return qualifying[:max_singles]


def run_shadow_cycle(*, games_provider: GamesProvider, props_provider: PropsProvider,
                      logs_provider: LogsProvider, injury_provider: InjuryProvider,
                      minutes_provider: MinutesProvider, shadow_logger: ShadowLogger,
                      shadow_sender: Sender, bankroll: float,
                      staking_config: StakingConfig = DEFAULT_CONFIG,
                      max_singles: int = 20, include_parlays: bool = False,
                      parlay_sizes: tuple[int, ...] = ALLOWED_SIZES) -> list[StakedLeg]:
    """En full shadow-cykel: utvärderar allt, loggar allt, skickar enbart
    [SHADOW]-märkta meddelanden via den injicerade sendern.

    Returnerar staplade SINGLAR (huvudläget) - de `max_singles` mest
    övertygande kvalificerade benen. Parlaybyggaren körs bara om
    `include_parlays=True` sätts explicit (loggas/notifieras men påverkar
    inte returvärdet)."""
    games = games_provider()
    legs = evaluate_candidate_legs(games, props_provider, logs_provider, injury_provider,
                                    minutes_provider, shadow_logger=shadow_logger)

    top_legs = _top_qualifying_singles(legs, max_singles)
    staked_singles = stake_legs(top_legs, bankroll=bankroll, config=staking_config)
    for s in staked_singles:
        shadow_logger.log_single(s)
        notify_staked_leg(s, shadow_sender)

    if include_parlays and sum(1 for leg in legs if leg.qualifies) >= 2:
        parlays: list[Parlay] = build_parlays(legs, sizes=parlay_sizes)
        staked_parlays: list[StakedParlay] = stake_parlays(parlays, bankroll=bankroll, config=staking_config)
        for p in staked_parlays:
            shadow_logger.log_parlay(p)
            notify_staked_parlay(p, shadow_sender)

    return staked_singles
