"""Riktig NHL-koppling för shadow-cykeln: Kambi (Paf/Svenska Spel/ATG) + ESPN.

** OVERIFIERAD ** (se nhl_markets.py/nhl_boxscore.py): samma mönster som
live_nba.py (en enda liga, samma struktur), men NHL:s Kambi-etiketter och
ESPN-boxscore-schema är inte bekräftade mot riktig data - ingen lokal
referenskod fanns kvar efter att NHL togs bort ur repot 12/11. Kör
denna i shadow-läge och läs utdatan noga (precis som NBA-körningen
avslöjade tre buggar) innan den litas på."""
from __future__ import annotations

import sys
import time
from collections.abc import Callable

from ..adapters import match_resolve
from ..adapters.espn import EspnAdapter
from ..adapters.kambi import KambiAdapter
from ..adapters.merge import merge_prop_lines
from ..adapters.nhl_boxscore import recent_game_logs_for_team
from ..adapters.nhl_markets import market_for_label
from ..schema import Book, Game, GameLog, InjuryStatus, PropLine, Sport

HOCKEY_BOOKS = (Book.PAF, Book.SVENSKA_SPEL, Book.ATG)


def build_games_provider(kambi: KambiAdapter, hours_ahead: float = 30.0) -> Callable[[], list[Game]]:
    def provider() -> list[Game]:
        by_id: dict[str, Game] = {}
        for book in HOCKEY_BOOKS:
            try:
                games = kambi.games(book, Sport.HOCKEY, hours_ahead)
            except Exception as exc:
                print(f"[live_hockey] {book.value}: kunde inte hämta matcher ({exc})", file=sys.stderr)
                continue
            for game in games:
                by_id.setdefault(game.id, game)
        return list(by_id.values())
    return provider


def build_props_provider(kambi: KambiAdapter) -> Callable[[Game], list[PropLine]]:
    def provider(game: Game) -> list[PropLine]:
        lines: list[PropLine] = []
        for book in HOCKEY_BOOKS:
            try:
                lines.extend(kambi.player_props(book, game, market_for_label, integer_line_policy="skip"))
            except Exception as exc:
                print(f"[live_hockey] {book.value} {game.id}: kunde inte hämta props ({exc})", file=sys.stderr)
                continue
        return merge_prop_lines(lines)
    return provider


def build_logs_and_minutes(
        espn: EspnAdapter, games: list[Game], before: float | None = None,
) -> tuple[Callable[[str, str], list[GameLog]], Callable[[PropLine], float | None]]:
    before = time.time() if before is None else before
    espn_games = espn.schedule(Sport.HOCKEY, hours_ahead=48.0, now=before)
    team_ids: set[str] = set()
    for game in games:
        resolved = match_resolve.resolve_espn_team_ids(game, espn_games)
        if resolved:
            team_ids.update(resolved)

    raw_logs: list[GameLog] = []
    for team_id in team_ids:
        try:
            raw_logs.extend(recent_game_logs_for_team(espn, team_id, before=before, max_games=15))
        except Exception as exc:
            print(f"[live_hockey] historik {team_id}: fel ({exc})", file=sys.stderr)
            continue
    dedup = {(g.game_id, g.player_id, g.stat): g for g in raw_logs}
    all_logs = list(dedup.values())

    def logs_provider(player_id: str, market: str) -> list[GameLog]:
        return [g for g in all_logs if g.player_id == player_id]

    def minutes_provider(prop: PropLine) -> float | None:
        if prop.player_id is None:
            return None
        rows = [g for g in all_logs if g.player_id == prop.player_id and g.minutes_played is not None]
        rows.sort(key=lambda g: g.game_ts, reverse=True)
        recent = [g.minutes_played for g in rows[:5]]
        return sum(recent) / len(recent) if recent else None

    return logs_provider, minutes_provider


def build_injury_provider(espn: EspnAdapter) -> Callable[[], dict[str, tuple[InjuryStatus, str]]]:
    def provider() -> dict[str, tuple[InjuryStatus, str]]:
        return espn.injuries(Sport.HOCKEY)
    return provider
