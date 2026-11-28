"""Kanoniska, sportoberoende datatyper för formengine.

Adaptrar (``formengine.adapters``) översätter rått käll-/bolagsformat till
dessa typer. Allt nedströms - statistikmotor, parlaymotor, staking,
rapportering - arbetar enbart mot dessa typer, vilket gör dem testbara
med fixtures utan live-nätverkstrafik.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Sport(str, Enum):
    NBA = "nba"
    FOOTBALL = "football"
    HOCKEY = "hockey"


class Book(str, Enum):
    PAF = "paf"
    SVENSKA_SPEL = "svenska_spel"
    ATG = "atg"


class InjuryStatus(str, Enum):
    """Spelartillgänglighet. Ordningen speglar fallande sannolikhet att spela."""

    OUT = "out"
    DOUBTFUL = "doubtful"
    QUESTIONABLE = "questionable"
    PROBABLE = "probable"
    AVAILABLE = "available"


@dataclass(frozen=True)
class Team:
    id: str
    name: str


@dataclass(frozen=True)
class Game:
    id: str
    sport: Sport
    start_ts: float
    home: Team
    away: Team
    league: str = ""


@dataclass(frozen=True)
class PlayerStatus:
    """Skade-/tillgänglighetsstatus för en spelare inför en specifik match."""

    player_id: str
    name: str
    team_id: str
    injury_status: InjuryStatus = InjuryStatus.AVAILABLE
    status_updated_ts: float | None = None


@dataclass(frozen=True)
class Odds:
    book: Book
    price: float  # decimalodds
    fetched_ts: float


@dataclass(frozen=True)
class PropLine:
    """En offererbar lina: spelarprop eller match-/lagsida."""

    id: str
    game: Game
    market: str  # t.ex. "player_points_over", "match_total_goals_over"
    line: float
    side: str  # "over" | "under" | "yes" | "no"
    player_id: str | None = None
    odds: tuple[Odds, ...] = field(default_factory=tuple)

    def best_odds(self, book: Book | None = None) -> Odds | None:
        candidates = [o for o in self.odds if book is None or o.book == book]
        if not candidates:
            return None
        return max(candidates, key=lambda o: o.price)


@dataclass(frozen=True)
class GameLog:
    """En historisk match-rad för en spelare, för en given stat.

    `stat` använder samma namngivning som `PropLine.market` (t.ex. "points",
    "shots_on_target") så att statistikmotorn kan slå upp rätt historik för
    en given lina.
    """

    game_id: str
    player_id: str
    stat: str
    value: float
    minutes_played: float | None
    is_home: bool
    opponent_id: str
    game_ts: float


@dataclass(frozen=True)
class SignalFlag:
    """Ett explicit, läsbart skäl till varför ett ben kvalificerar sig (eller inte)."""

    code: str
    detail: str


@dataclass(frozen=True)
class Leg:
    """En PropLine efter att statistikmotorn utvärderat den.

    `model_probability` är motorns skattade sannolikhet att linan träffar -
    beräknad enbart från historisk statistik/kontext, aldrig från
    marknadsodds eller closing-line-rörelser.
    """

    prop: PropLine
    hit_rate: float
    sample_size: int
    model_probability: float
    expected_minutes: float | None
    injury_status: InjuryStatus
    stable: bool
    signal_flags: tuple[SignalFlag, ...] = field(default_factory=tuple)

    @property
    def qualifies(self) -> bool:
        return self.stable and self.injury_status != InjuryStatus.OUT
