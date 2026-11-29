"""Matchar en Kambi-match mot ESPN:s schema för att hitta ESPN:s lag-id:n.

Kambis matchlistor ger bara lagnamn och ett Kambi-internt event-id - inte
ESPN:s numeriska lag-id, som krävs för `EspnAdapter.completed_team_games`
(historik). Porterat ur propsbot/sources/props_text.py (team_key/
same_match) - ren textmatchning, ingen CLV-koppling. Samma princip som
propsbot/nba_model.py:121-128 (`find_event`) använder för att slå ihop
Kambi- och ESPN-matcher.
"""
from __future__ import annotations

import re
from difflib import SequenceMatcher

from ..schema import Game

_STRIP_WORDS = ("fc", "cf", "afc", "sc", "ac", "ssc", "as", "tsg", "vfb", "vfl", "rb", "bk",
                "if", "ff", "fk", "sk", "the", "club")


def _normalize(name: str) -> str:
    s = re.sub(r"[^a-z0-9 ]", " ", name.lower())
    return " ".join(s.split())


def team_key(name: str) -> str:
    s = _normalize(name)
    for word in _STRIP_WORDS:
        s = re.sub(rf"\b{word}\b", " ", s)
    return " ".join(s.split())


def same_match(home_a: str, away_a: str, start_a: float, home_b: str, away_b: str,
               start_b: float, max_dt_s: float = 3 * 3600) -> bool:
    if abs(start_a - start_b) > max_dt_s:
        return False
    r1 = SequenceMatcher(None, team_key(home_a), team_key(home_b)).ratio()
    r2 = SequenceMatcher(None, team_key(away_a), team_key(away_b)).ratio()
    return min(r1, r2) >= 0.6 and (r1 + r2) / 2 >= 0.72


def resolve_espn_team_ids(game: Game, espn_games: list[Game]) -> tuple[str, str] | None:
    """(espn_home_id, espn_away_id) för `game` (t.ex. från Kambi), hittat genom
    att leta samma lagnamn + ungefär samma avsparkstid i ESPN:s egen matchlista.
    None om ingen rimlig match hittas."""
    for espn_game in espn_games:
        if same_match(game.home.name, game.away.name, game.start_ts,
                       espn_game.home.name, espn_game.away.name, espn_game.start_ts):
            return espn_game.home.id, espn_game.away.id
    return None
