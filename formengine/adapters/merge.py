"""Slår ihop PropLine-objekt från flera bolag till en lina med flera odds,
så `PropLine.best_odds()` kan välja bäst pris över Paf/Svenska Spel/ATG."""
from __future__ import annotations

from ..schema import PropLine


def merge_prop_lines(lines: list[PropLine]) -> list[PropLine]:
    merged: dict[tuple, PropLine] = {}
    for line in lines:
        key = (line.game.id, line.market, line.line, line.side, line.player_id)
        if key in merged:
            existing = merged[key]
            merged[key] = PropLine(id=existing.id, game=existing.game, market=existing.market,
                                     line=existing.line, side=existing.side,
                                     player_id=existing.player_id, odds=existing.odds + line.odds)
        else:
            merged[key] = line
    return list(merged.values())
