"""ESPN boxscore -> GameLog för NBA.

Schema och etiketter bekräftade mot propsbot/nba_model.py:142-178 (`box`/
`_box_load`): `summary`-svarets `boxscore.players[].statistics[].athletes[]`
har `stats`-listan i samma ordning som `labels`, där MIN är "34" eller
"34:12" och träff-/försöksstatistik (t.ex. "3PT": "4-10") anges som
"träffar-försök". Reimplementerad ren parsning, ingen CLV-koppling.
"""
from __future__ import annotations

from ..schema import Game, GameLog, Sport, Team
from .espn import EspnAdapter
from .names import name_key

BASE_STAT_LABELS = {
    "points": "PTS", "rebounds": "REB", "assists": "AST",
    "threes": "3PT", "steals": "STL", "blocks": "BLK",
}
COMBO_STATS = {
    "pra": ("points", "rebounds", "assists"),
    "pr": ("points", "rebounds"),
    "ra": ("rebounds", "assists"),
    "pa": ("points", "assists"),
}


def _stat_value(raw: str | None) -> float:
    s = str(raw or "").strip()
    if "-" in s and not s.startswith("-"):
        s = s.split("-")[0]
    try:
        return float(s)
    except ValueError:
        return 0.0


def _minutes_value(raw: str | None) -> float | None:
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


def parse_nba_boxscore(raw: dict, game: Game) -> list[GameLog]:
    """GameLog-rader (bas + kombinationsstats) för alla spelare som fick speltid."""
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
                minutes = _minutes_value(by_label.get("MIN"))
                if not minutes:
                    continue
                # name_key, inte ESPN:s athlete-id - samma nyckel som Kambis
                # spelarprops (adapters/names.py), annars matchar de aldrig ihop.
                display_name = (athlete_row.get("athlete") or {}).get("displayName") or ""
                if not display_name:
                    continue
                player_id = name_key(display_name)

                base_values = {stat: _stat_value(by_label.get(label))
                                for stat, label in BASE_STAT_LABELS.items()}
                for stat, value in base_values.items():
                    logs.append(GameLog(game_id=game.id, player_id=player_id, stat=stat, value=value,
                                          minutes_played=minutes, is_home=is_home,
                                          opponent_id=opponent_id, game_ts=game.start_ts))
                for combo, parts in COMBO_STATS.items():
                    logs.append(GameLog(game_id=game.id, player_id=player_id, stat=combo,
                                          value=sum(base_values[p] for p in parts), minutes_played=minutes,
                                          is_home=is_home, opponent_id=opponent_id, game_ts=game.start_ts))
    return logs


def recent_game_logs_for_team(espn: EspnAdapter, team_id: str, before: float,
                                max_games: int = 20) -> list[GameLog]:
    """GameLog-rader för alla spelare (båda lagen) i lagets senaste `max_games`
    avslutade matcher. Callern filtrerar sedan på player_id (se stats.hit_rate) -
    detta är den konkreta `logs_provider` som pipeline/engine.py förväntar sig,
    men behöver riktig nätverkstrafik (ingen mock) för att vara meningsfull live."""
    logs: list[GameLog] = []
    for start, event_id, opponent_id, is_home in espn.completed_team_games(
            Sport.NBA, team_id, before=before, max_games=max_games):
        raw = espn.summary(Sport.NBA, event_id)
        if not raw:
            continue
        home_id = team_id if is_home else (opponent_id or "")
        away_id = (opponent_id or "") if is_home else team_id
        game = Game(id=event_id, sport=Sport.NBA, start_ts=start,
                    home=Team(id=home_id, name=""), away=Team(id=away_id, name=""))
        logs.extend(parse_nba_boxscore(raw, game))
    return logs
