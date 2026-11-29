"""Riktig NBA-koppling för shadow-cykeln: Kambi (Paf/Svenska Spel/ATG) + ESPN.

Används av CLI-entrypointen `formengine.pipeline.run_shadow`. Gör riktiga
nätverksanrop när den körs - importeras bara av entrypointen, aldrig av
tester (de testar providers separat med fejkade fetch-funktioner).

Minutes-provider här är en enkel baseline (medel av senaste 5 matchers
minuter) - den fulla minutmodellen (blowout/B2B/lagkamrat-skift i
stats/minutes.py) kräver per-match matchbildsdata som inte är ihopkopplad
än. Det är ett känt, uttalat första-version-förenkling, inte en bugg.
"""
from __future__ import annotations

import sys
import time
from collections.abc import Callable

from ..adapters import match_resolve
from ..adapters.espn import EspnAdapter
from ..adapters.kambi import KambiAdapter
from ..adapters.merge import merge_prop_lines
from ..adapters.nba_boxscore import recent_game_logs_for_team
from ..adapters.nba_markets import market_for_label
from ..schema import Book, Game, GameLog, InjuryStatus, PropLine, Sport

NBA_BOOKS = (Book.PAF, Book.SVENSKA_SPEL, Book.ATG)


def build_games_provider(kambi: KambiAdapter, hours_ahead: float = 30.0) -> Callable[[], list[Game]]:
    """Ett bolags nätverksfel (timeout, 5xx) får aldrig stoppa hela cykeln -
    de andra bolagens matcher räcker för att köra vidare. Se live_nba-kommentar
    i run_shadow.py-loggen 2026-11-28: en enda Kambi-timeout kraschade annars
    allt, trots att två av tre bolag redan hade svarat."""
    def provider() -> list[Game]:
        by_id: dict[str, Game] = {}
        for book in NBA_BOOKS:
            try:
                games = kambi.games(book, Sport.NBA, hours_ahead)
            except Exception as exc:  # nätverksfel för ETT bolag ska inte stoppa resten
                print(f"[live_nba] {book.value}: kunde inte hämta matcher ({exc})", file=sys.stderr)
                continue
            for game in games:
                by_id.setdefault(game.id, game)
        return list(by_id.values())
    return provider


def build_props_provider(kambi: KambiAdapter) -> Callable[[Game], list[PropLine]]:
    def provider(game: Game) -> list[PropLine]:
        lines: list[PropLine] = []
        for book in NBA_BOOKS:
            try:
                lines.extend(kambi.player_props(book, game, market_for_label, integer_line_policy="skip"))
            except Exception as exc:  # nätverksfel för ETT bolag/match ska inte stoppa resten
                print(f"[live_nba] {book.value} {game.id}: kunde inte hämta props ({exc})", file=sys.stderr)
                continue
        return merge_prop_lines(lines)
    return provider


def build_logs_and_minutes(
        espn: EspnAdapter, games: list[Game], before: float | None = None,
) -> tuple[Callable[[str, str], list[GameLog]], Callable[[PropLine], float | None]]:
    """Hämtar historik en gång per lag för alla matcher i cykeln (inte per spelare).

    `games` kommer från Kambi och har bara interna platshållar-id:n för lag
    (`"{event_id}:home"` m.m.) - INTE ESPN:s egna numeriska lag-id:n, som
    krävs för att slå upp historik (`teams/{id}/schedule`). Varje match
    slås därför först ihop mot ESPN:s egen matchlista på lagnamn + tid
    (adapters/match_resolve.py, samma princip som
    propsbot/nba_model.py:121-128) för att hitta de riktiga ESPN-id:na.
    """
    before = time.time() if before is None else before
    espn_games = espn.schedule(Sport.NBA, hours_ahead=48.0, now=before)
    team_ids: set[str] = set()
    for game in games:
        resolved = match_resolve.resolve_espn_team_ids(game, espn_games)
        if resolved:
            team_ids.update(resolved)

    raw_logs: list[GameLog] = []
    for team_id in team_ids:
        raw_logs.extend(recent_game_logs_for_team(espn, team_id, before=before, max_games=20))
    # Ett lags fetch innehåller även motståndarnas spelare för samma match - om
    # motståndaren också hämtas separat (de spelar en annan match i cykeln) skulle
    # samma match annars räknas två gånger. Deduplicera på (match, spelare, stat).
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
        return espn.injuries(Sport.NBA)
    return provider
