"""Matchlistor och spelarprops från Kambis öppna oddsflöde.

Paf, Svenska Spel och ATG körs alla på Kambis plattform - samma JSON,
bara olika "offering"-kod. Bekräftat genom att jämföra
`diagnos/kambi_paf_lista.json` och `diagnos/kambi_svenskaspel_lista.json`
på data-grenen (CLV-erans självdiagnos): samma event-id:n, samma schema.
`kambi_offerings` i den gamla `settings.json` bekräftar att ATG också
är en Kambi-offering ("atg"). Den gamla adaptern
(`propsbot/sources/kambi_public.py`) används som referens men pratar
`OddsQuote`/CLV-flödet - den här modulen pratar enbart formengine.schema
och innehåller ingen CLV-logik.

OBS: inofficiellt flöde, formatet kan ändras utan förvarning.

betOffer-schemat (bekräftat mot propsbot/nba.py:95-148 OCH den sport-
oberoende `propsbot/sources/kambi_public.py:95-139`, samma fält för alla
Kambi-bolag och sporter): varje betOffer har en `criterion.englishLabel`
(vilken marknad) och en lista `outcomes` med `participant` (spelarnamn),
`participantId`, `odds` i tusendelar och antingen:
- ett eget `line` i tusendelar + `type` ("OT_OVER"/"OT_UNDER") - NBA-stilen
  (explicit över/under-par), eller
- inget `line` alls och en enda utfallsrad per spelare ("yes"-liknande,
  t.ex. målskytt-marknader) där linjen i stället ligger inbäddad i
  criterion-labeln ("To have 2+ shots" -> linje 1,5).

`market_map` är en funktion `criterion_label -> (marknad, fast_linje) | None`
som callern ger in - formengine/stats/-modulerna äger vilka marknader som
finns per sport, inte adaptern. `fast_linje` är `None` när outcome:s egen
`line` ska användas (NBA-stilen).
"""
from __future__ import annotations

import time
from collections.abc import Callable
from datetime import datetime

from ..schema import Book, Game, Odds, PropLine, Sport, Team
from .names import name_key

MarketMap = Callable[[str], tuple[str, float | None] | None]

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
    # Bekräftat exakt mot propsbot/nba.py:76 (basketball/nba) och
    # propsbot/sources/kambi_public.py:62 (football/all). NBA utan ligasegment
    # ("basketball/all") gav NCAA-collegematcher också - hittat i en riktig
    # shadow-körning 28/11 (lag som "Richmond Spiders" dök upp som "spelare").
    Sport.FOOTBALL: "football/all",
    Sport.HOCKEY: "icehockey/nhl",  # samma mönster som NBA - OVERIFIERAT, se nhl_markets.py
    Sport.NBA: "basketball/nba",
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
        raw = self._get(offering, f"listView/{sport_path}/all/all/matches.json",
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

    def player_props(self, book: Book, game: Game, market_map: MarketMap, *,
                      integer_line_policy: str = "shift") -> list[PropLine]:
        """Spelarprops för en match. `market_map` avgör vilka criterion-labels
        som är relevanta och vad de heter i formengine (se MarketMap ovan).

        `integer_line_policy` avgör vad en heltalslinje på outcome-nivå betyder:
        - "shift" (standard, fotbollens "minst N"-trösklar): N -> över N-0,5.
        - "skip" (NBA-regeln, se propsbot/nba.py:139-144): en heltalslinje kan
          sluta i push, vilket tidigare felaktigt räknades som vinst för över
          och överskattade sannolikheten - sådana linjer hoppas i stället över.
        """
        offering = OFFERING_BY_BOOK[book]
        raw = self._get(offering, f"betoffer/event/{game.id}.json",
                         {"includeParticipants": "true"})
        if not raw:
            return []
        props: dict[tuple[str, str, float, str], list[Odds]] = {}
        now = time.time()
        for bet_offer in raw.get("betOffers", []):
            label = (bet_offer.get("criterion", {}) or {}).get("englishLabel", "") or ""
            mapped = market_map(label.strip())
            if not mapped:
                continue
            market, fixed_line = mapped
            for outcome in bet_offer.get("outcomes", []):
                if outcome.get("status", "OPEN") != "OPEN" or outcome.get("odds") is None:
                    continue
                price = outcome["odds"] / 1000.0
                if price <= 1.0:
                    continue
                player = outcome.get("participant")
                # Kambis participantId är ett internt odds-id som aldrig sammanfaller
                # med ESPN:s athlete-id - spelaridentiteten är namnet, inte id:t
                # (se adapters/names.py). participantId krävs ändå som ett enkelt
                # kvalitetsfilter: saknas det är outcome:et en lagmarknad, inte en spelare.
                if not player or not outcome.get("participantId"):
                    continue
                player_id = name_key(player)
                side = self._outcome_side(outcome, fixed_line)
                if side is None:
                    continue
                line = self._outcome_line(outcome, fixed_line, integer_line_policy)
                if line is None:
                    continue
                key = (player_id, market, line, side)
                props.setdefault(key, []).append(Odds(book=book, price=price, fetched_ts=now))

        out = []
        for (player_id, market, line, side), odds_list in props.items():
            out.append(PropLine(
                id=f"{game.id}:{player_id}:{market}:{line}:{side}",
                game=game,
                market=market,
                line=line,
                side=side,
                player_id=player_id,
                odds=tuple(odds_list),
            ))
        return out

    @staticmethod
    def _outcome_side(outcome: dict, fixed_line: float | None) -> str | None:
        """None = okänt utfallstyp (t.ex. ett lags handicap/spread-utfall,
        som ÄVEN DET kan ha en participantId) - hoppas över.

        Hittad bugg (28/11, riktig shadow-körning): utan explicit typkrav
        föll laghandicap-marknader igenom som "over" och "spelaren" blev
        laget ("Richmond Spiders" m.fl.). `fixed_line` (satt av market_map
        bara för enkelriktade tröskelmarknader som målskytt) är nu det ENDA
        som tillåter att anta "over" utan en uttalad over/under/yes-etikett."""
        kind = (outcome.get("type") or "").upper()
        label = (outcome.get("englishLabel") or outcome.get("label") or "").strip().lower()
        if kind == "OT_OVER" or label in ("over", "yes"):
            return "over"
        if kind == "OT_UNDER" or label in ("under", "no"):
            return "under"
        if fixed_line is not None:
            return "over"  # enkelriktad tröskelmarknad (t.ex. målskytt) - utfallet ÄR spelaren
        return None

    @staticmethod
    def _outcome_line(outcome: dict, fixed_line: float | None, integer_line_policy: str) -> float | None:
        raw_line = outcome.get("line")
        if raw_line is not None:
            line = raw_line / 1000.0
            if abs(line - round(line)) < 1e-9:
                if integer_line_policy == "skip":
                    return None
                line -= 0.5
            return line
        if fixed_line is not None:
            return fixed_line
        return 0.5  # t.ex. en ren målskytt-marknad utan uttalad linje
