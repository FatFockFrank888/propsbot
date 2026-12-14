"""Spärrar från BettMoto (14/12) och utvärdering per spärr."""
import json

from propsbot import sides, sparr

S = {"sides_markets": ["1x2", "total", "ah"], "sides_min_edge": 0.03, "sides_max_edge": 0.10,
     "sides_alt_extra_edge": 0.01, "sides_odds_window": [1.60, 4.00], "sides_min_pin_limit": 1000,
     "max_odds_drop": 0.03, "sharp_against_pp": 2.0, "sharp_with_pp": 1.5, "sharp_min_age_s": 1800}
EVD = {"id": "k1", "home_team": "A", "away_team": "B", "commence_time": 10_000, "league": "L"}


def _ev(kambi_by_book, pin, tmp_path, s=S, smk=None):
    h = sides.History(tmp_path / "h.json")
    books = set(kambi_by_book)
    return {x["key"]: x for x in sides.evaluate(EVD, kambi_by_book, pin, s, h, 0, books, smk=smk)}


def test_match_block_stops_whole_match(tmp_path):
    good, bad = ("1x2", 0.0, "home"), ("total", 2.5, "over")
    pin = {good: (0.50, 20000, False), bad: (0.50, 20000, False)}
    r = _ev({"paf": {good: 2.10, bad: 2.40}}, pin, tmp_path)       # +5 % och +20 % (> tak 10 %)
    assert not r[good]["playable"] and any("matchspärr" in x for x in r[good]["reasons"])
    r = _ev({"paf": {good: 2.10, bad: 2.40}}, pin, tmp_path, dict(S, sides_match_block=False))
    assert r[good]["playable"]


def test_alt_line_anomaly_does_not_block_match(tmp_path):
    good, alt = ("1x2", 0.0, "home"), ("total", 4.5, "over")
    pin = {good: (0.50, 20000, False), alt: (0.20, 20000, True)}
    r = _ev({"paf": {good: 2.10, alt: 7.0}}, pin, tmp_path)
    assert r[good]["playable"]


def test_lone_price_outlier(tmp_path):
    k = ("1x2", 0.0, "home")
    pin = {k: (0.50, 20000, False)}
    r = _ev({"paf": {k: 2.30}, "atg": {k: 2.08}, "svenskaspel": {k: 2.08}}, pin, tmp_path)
    assert any("ensamt avvikande" in x for x in r[k]["reasons"])
    r = _ev({"paf": {k: 2.12}, "atg": {k: 2.08}, "svenskaspel": {k: 2.08}}, pin, tmp_path)
    assert r[k]["playable"]


def test_sources_disagree_is_data_error(tmp_path):
    k = ("total", 2.5, "over")
    pin = {k: (0.58, 20000, False)}
    r = _ev({"paf": {k: 2.10}}, pin, tmp_path, smk={k: (0.50, 100)})
    assert any("källorna oense" in x for x in r[k]["reasons"])


def test_codes_of():
    assert sparr.codes_of("edge 1.2% < 3%; matchspärr: huvudlinje total 2.5 over har edge 20.0%") == \
        ["lag_edge", "matchsparr"]
    assert sparr.codes_of("Smarkets håller inte med: edge mot börsen -1.0%") == ["smarkets_nej"]
    assert sparr.codes_of("edge 18.0% orimlig (> 15%) – gammal linje eller nyhet") == ["orimlig_edge"]
    assert sparr.codes_of("alternativ linje: huvudlinjen saknar värde åt samma håll") == ["alt_utan_huvudlinje"]
    assert sparr.codes_of("sharp money med oss: Pinnacle +2.0 pe") == []
    assert sparr.codes_of("") == []


def test_report(tmp_path):
    bets = [{"stopp": "edge 2.0% < 3%", "status": "vunnen", "insats_pct": 0.01, "resultat_enheter": 0.01,
             "odds": 2.0, "stangning": 1.9},
            {"stopp": "edge 2.0% < 3%; oddset har fallit 4.0% från 2.10 – för sent", "status": "förlorad",
             "insats_pct": 0.02, "resultat_enheter": -0.02, "odds": 2.0, "stangning": 2.1},
            {"stopp": "edge 2.5% < 3%", "status": "öppen", "insats_pct": 0.01, "odds": 2.0}]
    (tmp_path / "sides_skugga.json").write_text(json.dumps({"bets": bets}), encoding="utf-8")
    rows = {r["Spärr"]: r for r in sparr.report(tmp_path)}
    le = rows["lag_edge"]
    assert (le["Skuggspel"], le["Avgjorda"], le["Öppna"], le["Resultat (u, flat)"], le["ROI %"]) == (3, 2, 1, 0.0, 0.0)
    assert rows["oddsfall"]["ROI %"] == -100.0 and rows["oddsfall"]["Slog stängning %"] == 0.0
