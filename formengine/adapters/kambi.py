"""Matchlistor från Kambis öppna oddsflöde.

Paf, Svenska Spel och ATG körs alla på Kambis plattform - samma JSON,
bara olika "offering"-kod. Bekräftat genom att jämföra
`diagnos/kambi_paf_lista.json` och `diagnos/kambi_svenskaspel_lista.json`
på data-grenen (CLV-erans självdiagnos): samma event-id:n, samma schema.
`kambi_offerings` i den gamla `settings.json` bekräftar att ATG också
är en Kambi-offering ("atg"). Den gamla adaptern
(`propsbot/sources/kambi_public.py`) används som referens men pratar
`OddsQuote`/CLV-flödet - den här modulen pratar enbart formengine.schema
och innehåller ingen CLV-logik.

OBS: inofficiellt flöde, formatet kan ändras utan förvarning. Denna modul
hämtar bara MATCHLISTOR (Fas 1, steg 1). Att slå upp spelarprops/odds per
match (betOffers) läggs till i ett senare steg av Fas 1 - se docs/PLAN.md.
"""
from __future__ import annotations

import time
from collections.abc import Callable
from datetime import datetime

from ..schema import Book, Game, Sport, Team

Fetcher = Callable[[str, dict | None], dict | None]

BASES = (
    "https://eu-offering-api.kambicdn.com/offering/v2018",
    "https://eu-offering.kambicdn.org/offering/v2018",
)

OFFERING_BY_BOOK = {
    Book.PAF: "paf",
    Book.SVENSKA_SPEL: "svenskaspel",
    Book.ATG: "atg",
}

SPORT_PATH = {
    Sport.FOOTBALL: "football",
    Sport.HOCKEY: "icehockey",
    Sport.NBA: "basketball",
}


def _to_ts(iso: str) -> float:
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp()


class KambiAdapter:
    """Hämtar kommande matcher för ett Kambi-anslutet bolag (Paf/Svenska Spel/ATG)."""

    def __init__(self, fetch: Fetcher, market: str = "SE", lang: str = "en_GB") -> None:
        self._fetch = fetch
        self.market = market
        self.lang = lang

    def _get(self, offering: str, path: str, extra: dict | None = None) -> dict | None:
        params = {"lang": self.lang, "market": self.market, **(extra or {})}
        last_error: Exception | None = None
        for base in BASES:
            try:
                data = self._fetch(f"{base}/{offering}/{path}", params)
            except Exception as exc:  # fetchern avgör felklass; byt bas och försök igen
                last_error = exc
                continue
            if data is not None:
                return data
        if last_error is not None:
            raise last_error
        return None

    def games(self, book: Book, sport: Sport, hours_ahead: float, now: float | None = None) -> list[Game]:
        """Matcher som inte startat än, inom `hours_ahead` timmar."""
        offering = OFFERING_BY_BOOK[book]
        sport_path = SPORT_PATH[sport]
        raw = self._get(offering, f"listView/{sport_path}/all/all/all/matches.json",
                         {"useCombined": "true"})
        if not raw:
            return []
        now = time.time() if now is None else now
        games: list[Game] = []
        for item in raw.get("events", []):
            event = item.get("event", item)
            try:
                start = _to_ts(event["start"])
            except (KeyError, ValueError, TypeError):
                continue
            if not (now < start < now + hours_ahead * 3600):
                continue
            if event.get("state") not in (None, "NOT_STARTED"):
                continue
            event_id = str(event["id"])
            games.append(Game(
                id=event_id,
                sport=sport,
                start_ts=start,
                home=Team(id=f"{event_id}:home", name=event.get("homeName", "")),
                away=Team(id=f"{event_id}:away", name=event.get("awayName", "")),
                league=event.get("group", ""),
            ))
        return games
