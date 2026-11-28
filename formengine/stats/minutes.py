"""Förväntade minuter: baseline, utklassningsrisk, back-to-back, lagkamrat-skift.

`blowout_minutes` porterar matten ur propsbot/nba_minutes.py (p_blowout/
blowout_minutes) rakt av - ren statistik om hur minuter omfördelas vid
utklassningsrisk, ingen CLV-koppling. `expected_margin_home` är en
skattning av matchbilden (hur ojämn matchen väntas bli) - källan är valfri
(egen styrkerating, historiskt mönster); den används bara för att forma
minutfördelningen, inte för att värdera linan.
"""
from __future__ import annotations

import math

MARGIN_SD = 12.5
BLOWOUT_MARGIN = 15.0
BLOWOUT_MIN_LOSS = 6.0
STARTER_MINUTES = 26.0
MAX_MINUTES = 48.0
BACK_TO_BACK_STARTER_LOSS = 2.0  # minuter en startare i genomsnitt tappar på B2B


def _phi(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def p_blowout(expected_margin_home: float | None) -> float:
    """P(|slutmarginal| > 15), marginal ~ Normal(expected_margin_home, 12.5)."""
    mu = expected_margin_home or 0.0
    return (1.0 - _phi((BLOWOUT_MARGIN - mu) / MARGIN_SD)) + _phi((-BLOWOUT_MARGIN - mu) / MARGIN_SD)


BASE_BLOWOUT = p_blowout(0.0)


def blowout_minutes(baseline_minutes: dict[str, float],
                     expected_margin_home: float | None) -> dict[str, float]:
    """Minuter efter utklassningsrisk utöver ligasnittet. Lagets totalsumma oförändrad."""
    if expected_margin_home is None:
        return dict(baseline_minutes)
    extra = p_blowout(expected_margin_home) - BASE_BLOWOUT
    if extra <= 0:
        return dict(baseline_minutes)
    starters = {k: m for k, m in baseline_minutes.items() if m >= STARTER_MINUTES}
    bench = {k: m for k, m in baseline_minutes.items() if m < STARTER_MINUTES}
    lost = {k: min(m, extra * BLOWOUT_MIN_LOSS) for k, m in starters.items()}
    total_lost = sum(lost.values())
    bench_total = sum(bench.values()) or 1.0
    out: dict[str, float] = {}
    for player_id, minutes in baseline_minutes.items():
        if player_id in lost:
            out[player_id] = minutes - lost[player_id]
        else:
            out[player_id] = min(MAX_MINUTES, minutes + total_lost * minutes / bench_total)
    return out


def back_to_back_minutes(baseline_minutes: dict[str, float], is_back_to_back: bool) -> dict[str, float]:
    """Startare tappar några minuter på B2B, bänken får tillbaka proportionellt."""
    if not is_back_to_back:
        return dict(baseline_minutes)
    starters = {k: m for k, m in baseline_minutes.items() if m >= STARTER_MINUTES}
    bench = {k: m for k, m in baseline_minutes.items() if m < STARTER_MINUTES}
    lost = {k: min(m, BACK_TO_BACK_STARTER_LOSS) for k, m in starters.items()}
    total_lost = sum(lost.values())
    bench_total = sum(bench.values()) or 1.0
    out: dict[str, float] = {}
    for player_id, minutes in baseline_minutes.items():
        if player_id in lost:
            out[player_id] = minutes - lost[player_id]
        else:
            out[player_id] = min(MAX_MINUTES, minutes + total_lost * minutes / bench_total)
    return out


def redistribute_for_absence(baseline_minutes: dict[str, float], out_player_ids: set[str],
                              boost_pool: dict[str, float]) -> dict[str, float]:
    """Flyttar en skadad/vilad spelares minuter till `boost_pool` (t.ex. samma position),
    viktat efter deras befintliga minutandel. `boost_pool` = {player_id: vikt}."""
    freed = sum(m for pid, m in baseline_minutes.items() if pid in out_player_ids)
    out = {pid: m for pid, m in baseline_minutes.items() if pid not in out_player_ids}
    if freed <= 0 or not boost_pool:
        return out
    pool = {pid: w for pid, w in boost_pool.items() if pid in out}
    weight_total = sum(pool.values()) or 1.0
    for pid, weight in pool.items():
        out[pid] = min(MAX_MINUTES, out[pid] + freed * weight / weight_total)
    return out
