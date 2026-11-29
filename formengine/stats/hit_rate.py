"""Historisk träffsäkerhet mot en specifik lina.

Ingen marknadsdata används här - bara spelarens egna historiska rader
(``GameLog``). Lika linjer (push) räknas inte i täljare eller nämnare,
samma konvention som den gamla kedjan använde för heltalslinjer.
"""
from __future__ import annotations

from ..schema import GameLog, SignalFlag


def _covers(value: float, line: float, side: str) -> bool | None:
    if side == "over":
        if value > line:
            return True
        if value < line:
            return False
        return None  # push
    if side == "under":
        if value < line:
            return True
        if value > line:
            return False
        return None
    raise ValueError(f"okänd sida: {side!r}")


def filter_logs(logs: list[GameLog], *, player_id: str, stat: str,
                 window: int | None = None, is_home: bool | None = None) -> list[GameLog]:
    """Spelarens rader för en stat, sorterade nyast-först. `window` = senaste N."""
    rows = [g for g in logs if g.player_id == player_id and g.stat == stat
            and (is_home is None or g.is_home == is_home)]
    rows.sort(key=lambda g: g.game_ts, reverse=True)
    return rows[:window] if window else rows


def hit_rate(logs: list[GameLog], line: float, side: str) -> tuple[float, int]:
    """(träffandel, antal avgjorda rader exkl. push) för given lina/sida."""
    decided = [_covers(g.value, line, side) for g in logs]
    decided = [d for d in decided if d is not None]
    if not decided:
        return 0.0, 0
    return sum(decided) / len(decided), len(decided)


def hit_rate_windows(logs: list[GameLog], player_id: str, stat: str, line: float, side: str,
                      windows: tuple[int, ...] = (5, 10, 20)) -> dict[str, tuple[float, int]]:
    """Träffandel för flera fönster, t.ex. {"l5": (0.8, 5), "l10": (0.6, 10), "season": (0.65, 34)}."""
    out: dict[str, tuple[float, int]] = {}
    for w in windows:
        rows = filter_logs(logs, player_id=player_id, stat=stat, window=w)
        out[f"l{w}"] = hit_rate(rows, line, side)
    season_rows = filter_logs(logs, player_id=player_id, stat=stat)
    out["season"] = hit_rate(season_rows, line, side)
    for label, is_home in (("home", True), ("away", False)):
        rows = filter_logs(logs, player_id=player_id, stat=stat, is_home=is_home)
        out[label] = hit_rate(rows, line, side)
    return out


def signal_flags_for(windows: dict[str, tuple[float, int]], min_rate: float = 0.6) -> list[SignalFlag]:
    """Läsbara skäl: vilka fönster som stödjer linan och vilka som inte gör det."""
    flags: list[SignalFlag] = []
    for label, (rate, n) in windows.items():
        if n == 0:
            continue
        if rate >= min_rate:
            flags.append(SignalFlag(code=f"hit_rate_{label}",
                                     detail=f"{label}: {rate:.0%} ({n} avgjorda)"))
        elif rate < 0.4:
            flags.append(SignalFlag(code=f"hit_rate_{label}_weak",
                                     detail=f"{label}: endast {rate:.0%} ({n} avgjorda)"))
    return flags
