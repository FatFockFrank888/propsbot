"""Normaliserad spelaridentitet - den gemensamma nyckeln mellan Kambi (odds)
och ESPN (statistik).

Kritiskt: Kambis `participantId` och ESPN:s `athlete.id` är interna id:n
från två helt olika system och sammanfaller ALDRIG. Den befintliga
produktionskoden (propsbot/nba.py:143, propsbot/sources/props_text.py)
löser detta genom att slå ihop på NAMN istället - `name_key(namn)`. Alla
formengine-adaptrar måste göra samma sak: `PropLine.player_id` och
`GameLog.player_id` är båda `name_key(spelarens namn)`, aldrig ett
bolags- eller ESPN-internt id. Porterad ren textmatchning, ingen
CLV-koppling.
"""
from __future__ import annotations

import re
import unicodedata


def normalize_name(name: str) -> str:
    """'Martin Ødegaard' -> 'martin odegaard'."""
    s = unicodedata.normalize("NFKD", name)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("ø", "o").replace("Ø", "o").replace("æ", "ae").replace("ß", "ss")
    s = "".join(c if c.isalnum() or c == " " else " " for c in s.lower())
    return " ".join(s.split())


def person_name(raw: str) -> str:
    """'Saka, Bukayo' -> 'Bukayo Saka'. Tar bort tillägg i parentes."""
    raw = re.sub(r"\(.*?\)", "", raw).strip()
    if raw.count(",") == 1:
        last, first = (x.strip() for x in raw.split(","))
        raw = f"{first} {last}"
    return " ".join(raw.split())


def name_key(name: str) -> str:
    return normalize_name(person_name(name))
