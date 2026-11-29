"""Matchschema från ESPN:s publika scoreboard-API (ingen nyckel).

  site.api.espn.com/apis/site/v2/sports/{sport-path}/scoreboard?dates=YYYYMMDD

NBA och NHL har en enda ESPN-liga-path (`basketball/nba`, `hockey/nhl`).
Fotboll kräver en explicit ESPN-ligakod (t.ex. "eng.1", "esp.1") eftersom
ESPN inte har en samlad "football"-liga - se `league` i `schedule()`.

Detta är enbart matchschemat (Fas 1, steg 1). Boxscore/spelarstatistik för
hit-rate/minutes-motorn (Fas 2) och skadestatus (`injury.py`) läggs till i
ett senare steg av Fas 1 - se docs/PLAN.md.
"""
from __future__ import annotations

from collections.abc import Callable
from datetime import datetime, timedelta, timezone

from ..schema import Game, InjuryStatus, Sport, Team

Fetcher = Callable[[str, dict | None], dict | None]

SPORT_PATH = {
    Sport.NBA: "basketball/nba",
    Sport.HOCKEY: "hockey/nhl",
}

SITE_BASE = "https://site.api.espn.com/apis/site/v2/sports"

_STATUS_TEXT = {
    "out": InjuryStatus.OUT,
    "doubtful": InjuryStatus.DOUBTFUL,
    "questionable": InjuryStatus.QUESTIONABLE,
    "day-to-day": InjuryStatus.QUESTIONABLE,
    "probable": InjuryStatus.PROBABLE,
}


def _status_from_text(text: str) -> InjuryStatus:
    return _STATUS_TEXT.get(text.strip().lower(), InjuryStatus.AVAILABLE)


def _name_key(name: str) -> str:
    return "".join(ch for ch in name.lower() if ch.isalnum())


def _to_ts(iso: str) -> float:
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp()


class EspnAdapter:
    """Hämtar kommande matcher från ESPN:s scoreboard, en dag i taget."""

    def __init__(self, fetch: Fetcher) -> None:
        self._fetch = fetch

    def _league_path(self, sport: Sport, league: str | None) -> str:
        if sport is Sport.FOOTBALL:
            if not league:
                raise ValueError("fotboll kräver en explicit ESPN-ligakod, t.ex. 'eng.1'")
            return f"soccer/{league}"
        return SPORT_PATH[sport]

    def schedule_for_day(self, sport: Sport, day: str, league: str | None = None) -> list[Game]:
        """`day` på formen YYYYMMDD (ESPN:s eget format), lokal-ish dag i UTC."""
        path = self._league_path(sport, league)
        raw = self._fetch(f"{SITE_BASE}/{path}/scoreboard", {"dates": day})
        if not raw:
            return []
        games: list[Game] = []
        for event in raw.get("events", []):
            competitions = event.get("competitions") or [{}]
            competitors = {c.get("homeAway"): c.get("team", {}) for c in competitions[0].get("competitors", [])}
            if "home" not in competitors or "away" not in competitors:
                continue
            try:
                start = _to_ts(event["date"])
            except (KeyError, ValueError, TypeError):
                continue
            home = competitors["home"]
            away = competitors["away"]
            games.append(Game(
                id=str(event.get("id")),
                sport=sport,
                start_ts=start,
                home=Team(id=str(home.get("id")), name=home.get("displayName", "")),
                away=Team(id=str(away.get("id")), name=away.get("displayName", "")),
                league=event.get("season", {}).get("slug", "") if isinstance(event.get("season"), dict) else "",
            ))
        return games

    def schedule(self, sport: Sport, hours_ahead: float, league: str | None = None,
                 now: float | None = None) -> list[Game]:
        """Matcher inom `hours_ahead` timmar framåt, oavsett vilken ESPN-dag de hamnar på
        (ESPN:s dagar är i amerikansk tid, så en match kan ligga på "dagens" eller
        "morgondagens" ESPN-datum beroende på tidszon - båda hämtas och slås ihop)."""
        now_dt = datetime.now(timezone.utc) if now is None else datetime.fromtimestamp(now, tz=timezone.utc)
        now_ts = now_dt.timestamp()
        seen: dict[str, Game] = {}
        for offset in (0, 1):
            day = (now_dt + timedelta(days=offset)).strftime("%Y%m%d")
            for game in self.schedule_for_day(sport, day, league=league):
                if now_ts < game.start_ts < now_ts + hours_ahead * 3600:
                    seen[game.id] = game
        return list(seen.values())

    def summary(self, sport: Sport, event_id: str, league: str | None = None) -> dict | None:
        """Rått svar från ESPN:s `summary` - matchdata inkl. boxscore (`boxscore.players`)."""
        path = self._league_path(sport, league)
        return self._fetch(f"{SITE_BASE}/{path}/summary", {"event": event_id})

    def completed_team_games(self, sport: Sport, team_id: str, before: float,
                              league: str | None = None,
                              max_games: int | None = None) -> list[tuple[float, str, str | None, bool | None]]:
        """Lagets avslutade matcher före `before`: (start_ts, event_id, opponent_id, is_home),
        nyast först. Källa: `teams/{id}/schedule` (samma som propsbot/nba_model.py:214)."""
        path = self._league_path(sport, league)
        raw = self._fetch(f"{SITE_BASE}/{path}/teams/{team_id}/schedule", None)
        if not raw:
            return []
        rows: list[tuple[float, str, str | None, bool | None]] = []
        for event in raw.get("events", []) or []:
            competition = (event.get("competitions") or [{}])[0]
            status = (competition.get("status") or event.get("status") or {}).get("type", {})
            try:
                start = _to_ts(event["date"])
            except (KeyError, ValueError, TypeError):
                continue
            if not status.get("completed") or start >= before:
                continue
            opponent_id, is_home = None, None
            for competitor in competition.get("competitors", []) or []:
                cid = str(competitor.get("id") or (competitor.get("team") or {}).get("id") or "")
                if cid == str(team_id):
                    is_home = competitor.get("homeAway") == "home"
                elif cid:
                    opponent_id = cid
            rows.append((start, str(event.get("id")), opponent_id, is_home))
        rows.sort(key=lambda row: row[0], reverse=True)
        return rows[:max_games] if max_games else rows

    def injuries(self, sport: Sport, league: str | None = None) -> dict[str, tuple[InjuryStatus, str]]:
        """name_key -> (InjuryStatus, fritextkommentar). Tom dict vid saknad/trasig data."""
        path = self._league_path(sport, league)
        raw = self._fetch(f"{SITE_BASE}/{path}/injuries", None)
        out: dict[str, tuple[InjuryStatus, str]] = {}
        if not raw:
            return out
        for team in raw.get("injuries") or []:
            for item in team.get("injuries") or []:
                name = (item.get("athlete") or {}).get("displayName", "")
                if not name:
                    continue
                status_text = item.get("status") or (item.get("type") or {}).get("description") or ""
                comment = " ".join(str(item.get(k) or "") for k in ("shortComment", "longComment")).strip()
                out[_name_key(name)] = (_status_from_text(status_text), comment)
        return out
