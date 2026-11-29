"""ESPN roster/summary -> GameLog för fotboll.

Fotbollens `summary`-svar har en annan form än NBA:s (`rosters[]` istället
för `boxscore.players[]`, och `stats` som en lista `{name, value}` i
stället för parallella `labels`/`stats`-listor). Schema och spelade
minuter via bytesklockan bekräftade mot propsbot/player_model.py:88-122
och propsbot/quant/fb_minutes.py:28-50 - reimplementerad ren parsning,
ingen CLV-koppling.
"""
from __future__ import annotations

import re

from ..schema import Game, GameLog, Sport, Team
from .espn import EspnAdapter
from .names import name_key

STAT_NAMES = {
    "goal": ("totalGoals", "goals"),
    "assist": ("goalAssists", "assists"),
    "shots_on_target": ("shotsOnTarget", "shotsOnGoal"),
    "shots": ("totalShots", "shots"),
    "fouls": ("foulsCommitted", "fouls", "FC"),
}
MATCH_LEN = 90.0

_CLOCK_RE = re.compile(r"^\s*(\d+)'(?:\s*\+\s*\d+')?\s*$")


def _clock_minute(text: str | None) -> int | None:
    m = _CLOCK_RE.match(text or "")
    return int(m.group(1)) if m else None


def minutes_from_espn(entry: dict, match_len: float = MATCH_LEN) -> float | None:
    """Minuter för en rad i ESPN:s roster. None om bytesklockan inte går att tolka."""
    started = bool(entry.get("starter"))
    sub_minute = None
    for play in entry.get("plays") or []:
        if play.get("substitution"):
            sub_minute = _clock_minute((play.get("clock") or {}).get("displayValue"))
            if sub_minute is None:
                return None
    if started:
        if entry.get("subbedOut"):
            return float(min(sub_minute, match_len)) if sub_minute is not None else None
        return match_len
    if entry.get("subbedIn"):
        if sub_minute is None:
            return None
        return max(1.0, match_len - min(sub_minute, match_len))
    return 0.0


def _stat_values(entry: dict) -> dict[str, float]:
    out: dict[str, float] = {}
    for stat in entry.get("stats") or []:
        name = stat.get("name") or stat.get("abbreviation")
        if not name:
            continue
        raw = stat.get("value", stat.get("displayValue"))
        try:
            out[name] = float(raw)
        except (TypeError, ValueError):
            continue
    return out


def parse_football_roster(raw: dict, game: Game) -> list[GameLog]:
    """GameLog-rader för alla spelare (båda lagen) som startade eller byttes in."""
    logs: list[GameLog] = []
    opponent_of = {game.home.id: game.away.id, game.away.id: game.home.id}

    for team in raw.get("rosters", []) or []:
        team_id = str((team.get("team") or {}).get("id", ""))
        if team_id not in opponent_of:
            continue
        opponent_id = opponent_of[team_id]
        is_home = team_id == game.home.id

        for entry in team.get("roster", []) or []:
            started = bool(entry.get("starter"))
            subbed_in = bool(entry.get("subbedIn"))
            if not (started or subbed_in):
                continue
            # name_key, inte ESPN:s athlete-id - samma nyckel som Kambis spelarprops
            # (adapters/names.py), annars matchar de aldrig ihop.
            display_name = (entry.get("athlete") or {}).get("displayName") or ""
            if not display_name:
                continue
            player_id = name_key(display_name)
            minutes = minutes_from_espn(entry)
            if not minutes:
                continue
            stat_values = _stat_values(entry)
            for market, names in STAT_NAMES.items():
                value = next((stat_values[n] for n in names if n in stat_values), 0.0)
                logs.append(GameLog(game_id=game.id, player_id=player_id, stat=market, value=value,
                                      minutes_played=minutes, is_home=is_home,
                                      opponent_id=opponent_id, game_ts=game.start_ts))
    return logs


def recent_game_logs_for_team(espn: EspnAdapter, league: str, team_id: str, before: float,
                                max_games: int = 20) -> list[GameLog]:
    """Samma princip som nba_boxscore.recent_game_logs_for_team, för fotboll.
    `league` är ESPN:s ligakod (t.ex. "eng.1"), samma som schedule()/summary() tar."""
    logs: list[GameLog] = []
    for start, event_id, opponent_id, is_home in espn.completed_team_games(
            Sport.FOOTBALL, team_id, before=before, league=league, max_games=max_games):
        raw = espn.summary(Sport.FOOTBALL, event_id, league=league)
        if not raw:
            continue
        home_id = team_id if is_home else (opponent_id or "")
        away_id = (opponent_id or "") if is_home else team_id
        game = Game(id=event_id, sport=Sport.FOOTBALL, start_ts=start,
                    home=Team(id=home_id, name=""), away=Team(id=away_id, name=""))
        logs.extend(parse_football_roster(raw, game))
    return logs
