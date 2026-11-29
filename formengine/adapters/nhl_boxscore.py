"""ESPN boxscore -> GameLog för NHL.

** OVERIFIERAD ** (se nhl_markets.py): antagandet är att NHL:s
`summary`-svar följer samma mall som NBA:s (`boxscore.players[].
statistics[].athletes[]`, parallella `labels`/`stats`-listor), eftersom
ESPN använder samma lagidrottsmall för NBA/NHL/NFL/MLB. TOI ("time on
ice") antas komma som "MM:SS", liksom NBA:s MIN. Måste stämmas av mot
ett riktigt ESPN NHL-summary-svar innan detta används skarpt.
"""
from __future__ import annotations

from ..schema import Game, GameLog, Sport, Team
from .espn import EspnAdapter
from .names import name_key

BASE_STAT_LABELS = {
    "goals": "G", "assists": "A", "points": "PTS", "shots_on_goal": "SOG",
}


def _stat_value(raw: str | None) -> float:
    s = str(raw or "").strip()
    try:
        return float(s)
    except ValueError:
        return 0.0


def _toi_minutes(raw: str | None) -> float | None:
    s = str(raw or "").strip()
    if not s:
        return None
    if ":" in s:
        minutes, seconds = s.split(":")[:2]
        try:
            return float(minutes) + float(seconds) / 60.0
        except ValueError:
            return None
    try:
        return float(s)
    except ValueError:
        return None


def parse_nhl_boxscore(raw: dict, game: Game) -> list[GameLog]:
    logs: list[GameLog] = []
    opponent_of = {game.home.id: game.away.id, game.away.id: game.home.id}

    for team in (raw.get("boxscore") or {}).get("players", []) or []:
        team_id = str((team.get("team") or {}).get("id", ""))
        if team_id not in opponent_of:
            continue
        opponent_id = opponent_of[team_id]
        is_home = team_id == game.home.id

        for group in team.get("statistics", []) or []:
            labels = group.get("labels") or group.get("names") or []
            for athlete_row in group.get("athletes", []) or []:
                if athlete_row.get("didNotPlay"):
                    continue
                by_label = dict(zip(labels, athlete_row.get("stats") or []))
                toi = _toi_minutes(by_label.get("TOI"))
                if not toi:
                    continue
                # name_key, inte ESPN:s athlete-id - samma nyckel som Kambis
                # spelarprops (adapters/names.py), annars matchar de aldrig ihop.
                display_name = (athlete_row.get("athlete") or {}).get("displayName") or ""
                if not display_name:
                    continue
                player_id = name_key(display_name)
                for stat, label in BASE_STAT_LABELS.items():
                    value = _stat_value(by_label.get(label))
                    logs.append(GameLog(game_id=game.id, player_id=player_id, stat=stat, value=value,
                                          minutes_played=toi, is_home=is_home,
                                          opponent_id=opponent_id, game_ts=game.start_ts))
    return logs


def recent_game_logs_for_team(espn: EspnAdapter, team_id: str, before: float,
                                max_games: int = 20) -> list[GameLog]:
    """Samma princip som nba_boxscore.recent_game_logs_for_team, för NHL."""
    logs: list[GameLog] = []
    for start, event_id, opponent_id, is_home in espn.completed_team_games(
            Sport.HOCKEY, team_id, before=before, max_games=max_games):
        raw = espn.summary(Sport.HOCKEY, event_id)
        if not raw:
            continue
        home_id = team_id if is_home else (opponent_id or "")
        away_id = (opponent_id or "") if is_home else team_id
        game = Game(id=event_id, sport=Sport.HOCKEY, start_ts=start,
                    home=Team(id=home_id, name=""), away=Team(id=away_id, name=""))
        logs.extend(parse_nhl_boxscore(raw, game))
    return logs
