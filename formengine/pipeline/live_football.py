"""Riktig fotbollskoppling för shadow-cykeln: Kambi (Paf/Svenska Spel/ATG) + ESPN.

Samma princip som live_nba.py. Skillnaden: Kambi listar fotboll som EN
lista över alla ligor (ingen "all/nba"-motsvarighet), medan ESPN kräver
en specifik ligakod per anrop - därför hämtas ESPN-schemat för flera
ligor (samma urval som settings.json:s "sports", de ligor användaren
faktiskt spelar) och matchas mot Kambis matcher på lagnamn+tid."""
from __future__ import annotations

import sys
import time
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor

from ..adapters import match_resolve
from ..adapters.espn import EspnAdapter
from ..adapters.football_boxscore import recent_game_logs_for_team
from ..adapters.football_markets import market_for_label
from ..adapters.kambi import KambiAdapter
from ..adapters.merge import merge_prop_lines
from ..schema import Book, Game, GameLog, InjuryStatus, PropLine, Sport

FOOTBALL_BOOKS = (Book.PAF, Book.SVENSKA_SPEL, Book.ATG)

# Samma ligor som settings.json "sports" (de ligor användaren faktiskt spelar),
# ESPN-koder bekräftade mot propsbot/results.py:LEAGUES.
ESPN_LEAGUES = ("eng.1", "esp.1", "ger.1", "ita.1", "fra.1", "uefa.champions", "swe.1")


def build_games_provider(kambi: KambiAdapter, hours_ahead: float = 30.0) -> Callable[[], list[Game]]:
    def provider() -> list[Game]:
        by_id: dict[str, Game] = {}
        for book in FOOTBALL_BOOKS:
            try:
                games = kambi.games(book, Sport.FOOTBALL, hours_ahead)
            except Exception as exc:
                print(f"[live_football] {book.value}: kunde inte hämta matcher ({exc})", file=sys.stderr)
                continue
            for game in games:
                by_id.setdefault(game.id, game)
        return list(by_id.values())
    return provider


def build_props_provider(kambi: KambiAdapter) -> Callable[[Game], list[PropLine]]:
    def provider(game: Game) -> list[PropLine]:
        lines: list[PropLine] = []
        for book in FOOTBALL_BOOKS:
            try:
                lines.extend(kambi.player_props(book, game, market_for_label))
            except Exception as exc:
                print(f"[live_football] {book.value} {game.id}: kunde inte hämta props ({exc})", file=sys.stderr)
                continue
        return merge_prop_lines(lines)
    return provider


def _espn_games_across_leagues(espn: EspnAdapter, hours_ahead: float, now: float) -> list[tuple[str, Game]]:
    tagged: list[tuple[str, Game]] = []
    for league in ESPN_LEAGUES:
        try:
            games = espn.schedule(Sport.FOOTBALL, hours_ahead=hours_ahead, league=league, now=now)
        except Exception as exc:
            print(f"[live_football] ESPN {league}: kunde inte hämta schema ({exc})", file=sys.stderr)
            continue
        tagged.extend((league, g) for g in games)
    return tagged


def build_logs_and_minutes(
        espn: EspnAdapter, games: list[Game], before: float | None = None,
) -> tuple[Callable[[str, str], list[GameLog]], Callable[[PropLine], float | None]]:
    """Samma princip som live_nba.py: Kambis lag har bara interna
    platshållar-id:n, slås ihop mot ESPN:s egna scheman (flera ligor) på
    namn+tid för att hitta riktiga ESPN-lag-id:n - och VILKEN liga de hör
    till, eftersom historik-anropen kräver ligakoden."""
    before = time.time() if before is None else before
    espn_games = _espn_games_across_leagues(espn, hours_ahead=72.0, now=before)

    team_leagues: dict[str, str] = {}
    for game in games:
        plain_espn_games = [g for _league, g in espn_games]
        resolved = match_resolve.resolve_espn_team_ids(game, plain_espn_games)
        if not resolved:
            continue
        home_id, away_id = resolved
        matched_league = next(
            (league for league, g in espn_games if g.home.id in (home_id, away_id)
             or g.away.id in (home_id, away_id)),
            None,
        )
        if matched_league:
            team_leagues[home_id] = matched_league
            team_leagues[away_id] = matched_league

    def _fetch_team(item: tuple[str, str]) -> list[GameLog]:
        team_id, league = item
        try:
            return recent_game_logs_for_team(espn, league, team_id, before=before, max_games=15)
        except Exception as exc:
            print(f"[live_football] historik {team_id} ({league}): fel ({exc})", file=sys.stderr)
            return []

    raw_logs: list[GameLog] = []
    # Trådpool: ren I/O-väntan, JsonClient.get:s artighetsgräns (min_interval_s)
    # är trådsäker och gäller fortfarande per-process - se adapters/http.py.
    with ThreadPoolExecutor(max_workers=6) as pool:
        for logs in pool.map(_fetch_team, team_leagues.items()):
            raw_logs.extend(logs)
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
        merged: dict[str, tuple[InjuryStatus, str]] = {}
        for league in ESPN_LEAGUES:
            try:
                merged.update(espn.injuries(Sport.FOOTBALL, league=league))
            except Exception as exc:
                print(f"[live_football] skadestatus {league}: fel ({exc})", file=sys.stderr)
                continue
        return merged
    return provider
