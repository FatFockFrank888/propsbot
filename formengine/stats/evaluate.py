"""Knyter ihop hit_rate/stability/injury till ett utvärderat `Leg`.

Detta är statistikmotorns huvudingång - parlaymotorn (Fas 3) konsumerar
`Leg`-objekt, inte råa PropLine/GameLog.
"""
from __future__ import annotations

from ..schema import GameLog, InjuryStatus, Leg, PropLine
from . import hit_rate, injury, stability

_BLEND_WINDOWS = ("l5", "l10", "l20", "season")


def _blended_probability(windows: dict[str, tuple[float, int]]) -> float:
    weighted_sum = sum(rate * n for key, (rate, n) in windows.items() if key in _BLEND_WINDOWS)
    weight_total = sum(n for key, (rate, n) in windows.items() if key in _BLEND_WINDOWS)
    if weight_total == 0:
        return 0.5
    return weighted_sum / weight_total


def evaluate_leg(prop: PropLine, logs: list[GameLog], injury_status: InjuryStatus,
                  expected_minutes: float | None, *, min_rate: float = 0.6) -> Leg:
    """Utvärderar en PropLine mot spelarens historik och aktuell kontext."""
    assert prop.player_id is not None, "evaluate_leg kräver en spelarprop"
    windows = hit_rate.hit_rate_windows(logs, prop.player_id, prop.market, prop.line, prop.side)
    season_rate, season_n = windows["season"]

    values = [g.value for g in hit_rate.filter_logs(logs, player_id=prop.player_id, stat=prop.market)]
    stable, flags = stability.assess_stability(values)
    flags = list(flags) + hit_rate.signal_flags_for(windows, min_rate=min_rate)

    injury_flag = injury.signal_flag_for_status(injury_status, prop.player_id)
    if injury_flag:
        flags.append(injury_flag)

    return Leg(
        prop=prop,
        hit_rate=season_rate,
        sample_size=season_n,
        model_probability=_blended_probability(windows),
        expected_minutes=expected_minutes,
        injury_status=injury_status,
        stable=stable,
        signal_flags=tuple(flags),
    )
