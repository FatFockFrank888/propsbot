"""Shadow-loggning: skriver ALLA kandidatben (även avslagna) och parlayer till
lokala CSV-filer. Ingen nätverkstrafik, ingen skrivning till den skarpa
data-grenen - se docs/PLAN.md Fas 5. Full insyn: även avslagna ben loggas
med signalflaggor, så ingenting motorn överväger är dolt.
"""
from __future__ import annotations

import csv
import time
from pathlib import Path

from ..schema import Leg
from ..staking.leg_stake import StakedLeg
from ..staking.parlay_stake import StakedParlay

LEG_FIELDS = ["ts", "game_id", "player_id", "market", "side", "line", "hit_rate",
              "sample_size", "model_probability", "qualifies", "injury_status", "flags", "sport"]
SINGLE_FIELDS = ["ts", "game_id", "player_id", "market", "side", "line", "book", "odds",
                  "hit_rate", "sample_size", "model_probability", "stake_fraction", "stake_amount", "sport"]
# "sport" läggs sist, inte infogat mitt i - befintliga rader på shadow-data-grenen
# saknar kolumnen men förblir läsbara (CSV-läsare lämnar bara sista fältet tomt),
# och Sheet-formler som redan pekar på kolumnbokstäver (J, M, ...) slutar inte fungera.
PARLAY_FIELDS = ["ts", "size", "combined_probability", "combined_decimal_odds",
                  "stake_fraction", "stake_amount", "player_ids"]


class ShadowLogger:
    def __init__(self, directory: str | Path) -> None:
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self._legs_path = self.directory / "legs.csv"
        self._singles_path = self.directory / "singles.csv"
        self._parlays_path = self.directory / "parlays.csv"
        self._ensure_header(self._legs_path, LEG_FIELDS)
        self._ensure_header(self._singles_path, SINGLE_FIELDS)
        self._ensure_header(self._parlays_path, PARLAY_FIELDS)

    @staticmethod
    def _ensure_header(path: Path, fields: list[str]) -> None:
        if not path.exists():
            with path.open("w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(fields)

    def log_leg(self, leg: Leg, now: float | None = None) -> None:
        now = time.time() if now is None else now
        flags = ";".join(flag.code for flag in leg.signal_flags)
        row = [now, leg.prop.game.id, leg.prop.player_id, leg.prop.market, leg.prop.side,
               leg.prop.line, leg.hit_rate, leg.sample_size, leg.model_probability,
               leg.qualifies, leg.injury_status.value, flags, leg.prop.game.sport.value]
        with self._legs_path.open("a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(row)

    def log_single(self, staked: StakedLeg, now: float | None = None) -> None:
        now = time.time() if now is None else now
        leg = staked.leg
        row = [now, leg.prop.game.id, leg.prop.player_id, leg.prop.market, leg.prop.side,
               leg.prop.line, staked.book.value, staked.odds, leg.hit_rate, leg.sample_size,
               leg.model_probability, staked.stake_fraction, staked.stake_amount, leg.prop.game.sport.value]
        with self._singles_path.open("a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(row)

    def read_singles(self) -> list[dict]:
        with self._singles_path.open(newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def log_parlay(self, staked: StakedParlay, now: float | None = None) -> None:
        now = time.time() if now is None else now
        player_ids = "+".join(leg.prop.player_id or "?" for leg in staked.parlay.legs)
        row = [now, staked.parlay.size, staked.parlay.combined_probability,
               staked.parlay.combined_decimal_odds, staked.stake_fraction,
               staked.stake_amount, player_ids]
        with self._parlays_path.open("a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(row)

    def read_legs(self) -> list[dict]:
        with self._legs_path.open(newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def read_parlays(self) -> list[dict]:
        with self._parlays_path.open(newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
