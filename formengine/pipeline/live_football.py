"""Riktig fotbollskoppling för shadow-cykeln: Kambi (Paf/Svenska Spel/ATG) + ESPN.

Samma princip som live_nba.py. Skillnaden: Kambi listar fotboll som EN
lista över alla ligor (ingen "all/nba"-motsvarighet), medan ESPN kräver
en specifik ligakod per anrop - därför hämtas ESPN-schemat för flera
ligor och matchas mot Kambis matcher på lagnamn+tid.

**Liga-rotation (tillagd 2026-11-29, riktig bugg):** Tre riktiga
shadow-körningar i rad blev avbrutna av CI-tidsgränsen (15, sedan 25 min)
trots en trådpool för nätverksanropen - grundorsaken var INTE
nätverkslatens utan JsonClient:s artighetspaus (min_interval_s), som
gäller globalt per anropsSTART oavsett antal trådar. Med alla ligor
globalt (användaren vill ha full bredd, t.ex. MLS, inte bara topp-5) blir
antalet Kambi-anrop (matcher × 3 bolag) för stort för att hinnas med
inom en enda 30-minuterscykel utan att lätta på paceringen - vilket
skulle öka risken att bli rate-limitad av Kambis inofficiella flöde (slår
då ut BÅDE shadow-systemet och den gamla skarpa boten). Löst genom att
dela upp hela liga-universumet i roterande "shards" baserat på
väggklockan - varje 30-minuterscykel täcker bara EN shard, så FULL
bredd ändå täcks över några timmar i stället för varje cykel. Ingen
nätverksanrops-ökning, ingen scope-minskning - bara utspridd i tiden."""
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

# Fulla liga-universumet: topp-5 + settings.json:s "playable_books" (ligorna
# användaren faktiskt spelar hos Paf/Svenska Spel/ATG utöver toppligorna),
# i ESPN:s ligakoder. "Brazil / Copa do Brasil" är uteslutet - osäker
# ESPN-kod, ingen träff att verifiera mot utan en riktig körning.
ESPN_LEAGUES = (
    "eng.1", "esp.1", "ger.1", "ita.1", "fra.1", "uefa.champions", "swe.1",
    "bel.1", "sco.1", "tur.1", "den.1", "nor.1", "aut.1", "sui.1", "gre.1",
    "usa.1", "bra.1", "arg.1", "uefa.europa", "uefa.europa.conf", "aus.1", "mex.1",
)

LEAGUE_SHARDS = 4  # full täckning var ~2h (4 x 30-minuterscykler) i stället för varje cykel
_SHARD_WINDOW_S = 30 * 60


def current_shard_leagues(now: float | None = None) -> tuple[str, ...]:
    """Vilka ligor den HÄR cykeln täcker - deterministiskt av väggklockan,
    inget sparat tillstånd behövs mellan CI-körningar."""
    now = time.time() if now is None else now
    shard_index = int(now // _SHARD_WINDOW_S) % LEAGUE_SHARDS
    return tuple(league for i, league in enumerate(ESPN_LEAGUES) if i % LEAGUE_SHARDS == shard_index)


def build_games_provider(kambi: KambiAdapter, espn: EspnAdapter, hours_ahead: float = 30.0,
                          now: float | None = None) -> Callable[[], list[Game]]:
    """Filtrerar Kambis (annars globala) matcher till den här cykelns
    liga-shard INNAN props hämtas - det är själva poängen, annars hade
    hela vinsten av rotationen ätits upp av att fortfarande hämta props
    för matcher i ligor som inte täcks den här cykeln."""
    now = time.time() if now is None else now
    shard = current_shard_leagues(now)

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
        all_games = list(by_id.values())
        if not all_games:
            return []
        espn_games = [g for _league, g in _espn_games_for_leagues(espn, shard, hours_ahead=72.0, now=now)]
        return [g for g in all_games if match_resolve.resolve_espn_team_ids(g, espn_games)]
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


def _espn_games_for_leagues(espn: EspnAdapter, leagues: tuple[str, ...], hours_ahead: float,
                             now: float) -> list[tuple[str, Game]]:
    tagged: list[tuple[str, Game]] = []
    for league in leagues:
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
    till, eftersom historik-anropen kräver ligakoden. `games` kommer redan
    liga-shard-filtrerat från build_games_provider, så bara den här
    cykelns shard behöver slås upp här också (annars hade hela
    liga-universumet ESPN-schemats i onödan)."""
    before = time.time() if before is None else before
    espn_games = _espn_games_for_leagues(espn, current_shard_leagues(before), hours_ahead=72.0, now=before)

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
