"""Tolkar rader ur Entropia Universe chat.log och avgör om de är en HOF/ATH/global för din avatar."""
import re
from dataclasses import dataclass
from typing import Optional

VALUE_RE = re.compile(r"value of ([\d.,]+)\s*PED", re.I)
CHANNEL_RE = re.compile(r"\[(Globals?)\]", re.I)


@dataclass
class Event:
    kind: str          # "hof" | "ath" | "global"
    value_ped: Optional[float]
    raw: str


def _to_float(s: str) -> Optional[float]:
    s = s.strip().rstrip(".,")
    # "1,234.56" (komma som tusental) eller "1234.56"
    s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


def parse_line(line: str, avatar: str, triggers=("hof",)) -> Optional[Event]:
    """Returnerar Event om raden är en global för `avatar` som matchar någon av `triggers`."""
    if not CHANNEL_RE.search(line):
        return None
    if avatar.lower() not in line.lower():
        return None
    low = line.lower()
    kind = None
    if "hall of fame" in low:
        kind = "hof"
    elif "all time high" in low or " ath" in low:
        kind = "ath"
    else:
        kind = "global"
    if kind not in triggers:
        return None
    m = VALUE_RE.search(line)
    return Event(kind, _to_float(m.group(1)) if m else None, line.rstrip("\n"))
