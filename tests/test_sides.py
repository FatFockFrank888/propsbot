"""Fotboll sides & totals mot Pinnacle."""
from propsbot import sides
from propsbot.ledger import Ledger

S = {"sides_markets": ["1x2", "total", "ah"], "sides_min_edge": 0.03, "sides_max_edge": 0.10,
     "sides_alt_extra_edge": 0.01, "sides_odds_window": [1.60, 4.00], "sides_min_pin_limit": 1000,
     "max_odds_drop": 0.03, "sharp_against_pp": 2.0, "sharp_with_pp": 1.5, "sharp_min_age_s": 1800,
     "sides_max_units": 3}
EVD = {"id": "k1", "home_team": "A", "away_team": "B", "commence_time": 10_000, "league": "L"}


def _eval(kambi, pin, tmp_path, now=0, s=S):
    h = sides.History(tmp_path / "h.json")
    return {x["key"]: x for x in sides.evaluate(EVD, {"unibet": kambi}, pin, s, h, now, {"unibet"})}, h


def test_edge_rules_and_one_per_match(tmp_path):
    kambi = {("1x2", 0.0, "home"): 2.20, ("total", 2.5, "over"): 2.10, ("ah", -0.5, "home"): 2.18,
             ("1x2", 0.0, "away"): 5.0, ("total", 3.5, "over"): 3.30}
    pin = {("1x2", 0.0, "home"): (0.48, 20000, False),        # edge +5,6 %
           ("total", 2.5, "over"): (0.50, 20000, False),      # edge +5,0 %
           ("ah", -0.5, "home"): (0.48, 20000, True),         # +4,6 %, alternativ
           ("1x2", 0.0, "away"): (0.24, 20000, False),        # +20 % -> orimlig + utanför oddsram
           ("total", 3.5, "over"): (0.32, 500, False)}        # +5,6 % men svag referens
    r, _ = _eval(kambi, pin, tmp_path, s=dict(S, sides_match_block=False))   # matchspärren testas i test_sparr
    assert r[("1x2", 0.0, "home")]["playable"]
    assert not r[("total", 2.5, "over")]["playable"]          # ett spel per match
    assert "redan ett spel" in r[("total", 2.5, "over")]["reasons"][-1]
    assert any("orimlig" in x for x in r[("1x2", 0.0, "away")]["reasons"])
    assert any("gräns" in x for x in r[("total", 3.5, "over")]["reasons"])


def test_odds_drop_and_sharp_against(tmp_path):
    k = ("total", 2.5, "under")
    _, h = _eval({k: 2.20}, {k: (0.50, 20000, False)}, tmp_path, now=0)
    h.save(0)
    r, _ = _eval({k: 2.10}, {k: (0.47, 20000, False)}, tmp_path, now=3600)
    reasons = " ".join(r[k]["reasons"])
    assert "fallit" in reasons and "sharp money mot oss" in reasons


def test_settle(tmp_path):
    lg = Ledger(tmp_path / "s.json")
    def bet(mk, ln, side, mid):
        return {"key": f"{mid}|{mk}|{ln}|{side}", "match_id": mid, "spelare_id": "match", "marknad": mk,
                "linje": ln, "sida": side, "odds": 2.0, "insats_pct": 0.004, "status": "öppen",
                "match": "A – B", "spel_text": "x", "bokford": 1}
    lg.bets = [bet("1x2", 0.0, "draw", "m1"), bet("total", 2.5, "over", "m2"), bet("ah", -0.5, "home", "m3"),
               bet("ah", 1.5, "away", "m4")]
    sides.settle(lg, {"m1": (1, 1), "m2": (2, 0), "m3": (1, 0), "m4": (2, 0)})
    assert [b["status"] for b in lg.bets] == ["vunnen", "förlorad", "vunnen", "förlorad"]
    assert lg.bets[0]["resultat_enheter"] == 0.004


def test_parsers():
    raw = {"betOffers": [
        {"criterion": {"englishLabel": "Full Time"}, "outcomes": [
            {"type": "OT_ONE", "odds": 1700}, {"type": "OT_CROSS", "odds": 3950}, {"type": "OT_TWO", "odds": 5500}]},
        {"criterion": {"englishLabel": "Total Goals"}, "outcomes": [
            {"type": "OT_OVER", "line": 2500, "odds": 1810}, {"type": "OT_UNDER", "line": 2500, "odds": 2000}]},
        {"criterion": {"englishLabel": "Asian Handicap"}, "outcomes": [
            {"label": "A", "line": -750, "odds": 1800}, {"label": "B", "line": 750, "odds": 1960}]},
        {"criterion": {"englishLabel": "Asian Handicap"}, "outcomes": [
            {"label": "A", "line": -500, "odds": 1630}, {"label": "B", "line": 500, "odds": 2200}]}]}
    km = sides.kambi_main(raw, "A", "B")
    assert km[("1x2", 0.0, "draw")] == 3.95 and km[("total", 2.5, "under")] == 2.0
    assert km[("ah", -0.5, "home")] == 1.63 and km[("ah", -0.75, "home")] == 1.80
    pin = sides.pinnacle_main([
        {"matchupId": 7, "period": 0, "type": "total", "isAlternate": False, "limits": [{"amount": 20000}],
         "prices": [{"designation": "over", "points": 2.5, "price": -110}, {"designation": "under", "points": 2.5, "price": -100}]},
        {"matchupId": 8, "period": 0, "type": "total", "prices": [{"designation": "over", "points": 9.5, "price": 100},
                                                                  {"designation": "under", "points": 9.5, "price": -120}]}], 7)
    assert set(pin) == {("total", 2.5, "over"), ("total", 2.5, "under")}
    assert abs(sum(v[0] for v in pin.values()) - 1) < 1e-9


def test_espn_import():
    from propsbot.sources.http import JsonClient  # noqa: F401 – samma import som sides.run använder
    import inspect
    assert "from .sources.http import JsonClient" in inspect.getsource(sides.run)


def test_asian_settlement():
    r = sides.result_units
    st = 0.01
    assert r("ah", 0.0, "home", 1, 1, 2.0, st) == 0.0                          # hel linje: push
    assert abs(r("ah", -0.25, "home", 1, 1, 2.0, st) + 0.005) < 1e-12          # halv förlust
    assert abs(r("ah", -0.75, "home", 2, 1, 2.0, st) - 0.005) < 1e-12          # halv vinst
    assert abs(r("ah", -0.75, "home", 3, 1, 2.0, st) - 0.01) < 1e-12           # full vinst
    assert abs(r("ah", 0.25, "away", 1, 1, 2.0, st) - 0.005) < 1e-12           # borta +0.25 oavgjort: halv vinst
    assert abs(r("total", 2.25, "over", 1, 1, 2.0, st) + 0.005) < 1e-12        # 2 mål: halv förlust
    assert abs(r("total", 2.75, "under", 2, 1, 2.0, st) + 0.005) < 1e-12       # 3 mål: halv förlust
    assert r("total", 3.0, "under", 2, 1, 2.0, st) == 0.0                       # 3 mål: push
    assert sides.parts(2.25) == [2.0, 2.5] and sides.parts(-0.75) == [-1.0, -0.5] and sides.parts(1.0) == [1.0]


def test_asian_total_parsed_and_status_push(tmp_path):
    raw = {"betOffers": [{"criterion": {"englishLabel": "Asian Total"}, "outcomes": [
        {"type": "OT_OVER", "line": 2250, "odds": 1580}, {"type": "OT_UNDER", "line": 2250, "odds": 2300}]}]}
    assert sides.kambi_main(raw, "A", "B")[("total", 2.25, "under")] == 2.30
    lg = Ledger(tmp_path / "s.json")
    lg.bets = [{"key": "k", "match_id": "m", "spelare_id": "match", "marknad": "ah", "linje": 0.0, "sida": "home",
                "odds": 1.9, "insats_pct": 0.004, "status": "öppen", "match": "A – B", "spel_text": "x", "bokford": 1}]
    sides.settle(lg, {"m": (0, 0)})
    assert lg.bets[0]["status"] == "push" and lg.bets[0]["resultat_enheter"] == 0.0


def test_pinnacle_limit_tiers(tmp_path):
    s = dict(S, sides_min_pin_limit=500, sides_low_limit=2000, sides_low_limit_extra_edge=0.01)
    k = ("total", 2.5, "over")
    h = sides.History(tmp_path / "h.json")
    def ev(lim):
        return sides.evaluate(EVD, {"unibet": {k: 2.07}}, {k: (0.50, lim, False)}, s, h, 0, {"unibet"})[0]
    assert ev(5000)["playable"]                       # edge 3,5 % >= 3 %
    low = ev(1000)                                    # svag referens: kräver 4 %
    assert not low["playable"] and "gräns 1000" in low["reasons"][0]
    assert any("för svag referens" in r for r in ev(400)["reasons"])


def test_smarkets_second_reference(tmp_path):
    import time
    from propsbot.sides import History, evaluate
    s = {"sides_min_edge": 0.03, "sides_max_edge": 0.10, "sides_odds_window": [1.4, 6.0], "sides_min_pin_limit": 500,
         "sides_low_limit": 2000, "playable_books": ["unibet"]}
    evd = {"id": "e1", "home_team": "A", "away_team": "B", "commence_time": time.time() + 7200}
    kambi = {"unibet": {("total", 2.5, "over"): 2.10}}
    pin = {("total", 2.5, "over"): (0.52, 5000, False)}
    h = History(tmp_path / "h.json")
    x = evaluate(evd, kambi, pin, s, h, time.time(), {"unibet"})[0]                    # bara Pinnacle
    assert x["playable"] and abs(x["edge"] - (0.52 * 2.10 - 1)) < 1e-9
    x = evaluate(evd, kambi, pin, s, h, time.time(), {"unibet"}, smk={("total", 2.5, "over"): (0.50, 100)})[0]
    assert abs(x["p"] - 0.51) < 1e-9 and x["p_pin"] == 0.52 and x["p_smk"] == 0.50 and x["playable"]
    x = evaluate(evd, kambi, pin, s, h, time.time(), {"unibet"}, smk={("total", 2.5, "over"): (0.46, 100)})[0]
    assert not x["playable"] and any("Smarkets håller inte med" in r for r in x["reasons"])


def test_corners_vs_smarkets(tmp_path):
    import time
    from propsbot.sides import History, evaluate, result_units
    s = {"sides_min_edge": 0.03, "sides_max_edge": 0.10, "sides_odds_window": [1.4, 6.0], "playable_books": ["unibet"],
         "sides_markets": ["corners"]}
    evd = {"id": "e1", "home_team": "A", "away_team": "B", "commence_time": time.time() + 7200}
    kambi = {"unibet": {("corners", 9.5, "over"): 2.10}}
    h = History(tmp_path / "h.json")
    assert evaluate(evd, kambi, {}, s, h, time.time(), {"unibet"}) == []                     # ingen referens
    x = evaluate(evd, kambi, {}, s, h, time.time(), {"unibet"}, smk={("corners", 9.5, "over"): (0.52, 150)})[0]
    assert abs(x["edge"] - ((0.52 - 0.0075) * 2.10 - 1)) < 1e-9 and x["playable"]             # försiktigt pris
    x = evaluate(evd, kambi, {}, s, h, time.time(), {"unibet"}, smk={("corners", 9.5, "over"): (0.49, 150)})[0]
    assert not x["playable"]                                                                   # 2,9 % < 4 %
    assert result_units("corners", 9.5, "over", 6, 4, 2.0, 0.01) > 0 and result_units("corners", 9.5, "over", 5, 4, 2.0, 0.01) < 0


def test_kambi_corner_handicap_and_team_totals():
    from propsbot.sides import kambi_main, result_units
    raw = {"betOffers": [
        {"criterion": {"englishLabel": "Corners 3-Way Handicap"}, "outcomes": [
            {"type": "OT_ONE", "line": -2000, "odds": 2020}, {"type": "OT_CROSS", "line": -2000, "odds": 4000},
            {"type": "OT_TWO", "line": -2000, "odds": 1880}]},
        {"criterion": {"englishLabel": "Total Corners by Borussia Dortmund"}, "outcomes": [
            {"type": "OT_OVER", "line": 6500, "odds": 1730}, {"type": "OT_UNDER", "line": 6500, "odds": 1960}]}]}
    out = kambi_main(raw, "Borussia Dortmund", "Elversberg")
    assert out[("cah", -2.5, "home")] == 2.02 and out[("cah", 1.5, "away")] == 1.88
    assert out[("corners_home", 6.5, "over")] == 1.73
    # hemma -2.5: 7-4 vinner, 6-4 förlorar; borta +1.5 (= kryss+2 i 3-vägs -2): 5-4 vinner, 7-4 förlorar
    assert result_units("cah", -2.5, "home", 7, 4, 2.0, 1) > 0 and result_units("cah", -2.5, "home", 6, 4, 2.0, 1) < 0
    assert result_units("cah", 1.5, "away", 5, 4, 2.0, 1) > 0 and result_units("cah", 1.5, "away", 7, 4, 2.0, 1) < 0


def test_void_and_manual(tmp_path, monkeypatch):
    """Uppskjuten/inställd match blir void (struken, 0) efter 48 h; manuell rättning går före källorna."""
    import json
    lg = Ledger(tmp_path / "s.json")
    b = {"key": "m1|1x2|0|draw", "match_id": "m1", "spelare_id": "match", "marknad": "1x2", "linje": 0.0, "sida": "draw",
         "odds": 4.1, "insats_pct": 0.002, "status": "öppen", "match": "A – B", "spel_text": "1X2: X", "bokford": 1,
         "hemma": "A", "borta": "B", "avspark": 1000.0}
    lg.bets = [dict(b), dict(b, key="m2|total|2.5|under", match_id="m2", marknad="total", linje=2.5, sida="under")]

    class Src:
        def __init__(self, *a, why=None):
            self.why = why
        def final_score(self, *a):
            return None
        def void_reason(self, *a):
            return self.why
    import propsbot.results as R
    import propsbot.sources.fotmob as FM
    import propsbot.sources.livescore as LS
    monkeypatch.setattr(R, "EspnResults", lambda c: Src())
    monkeypatch.setattr(FM, "FotmobResults", lambda c: Src(why="uppskjuten"))
    monkeypatch.setattr(LS, "LivescoreResults", lambda c: Src())
    assert sides.espn_scores(lg.bets, None, 1000.0 + 24 * 3600) == {}          # före 48 h: vänta
    sc = sides.espn_scores(lg.bets, None, 1000.0 + 49 * 3600)
    assert sc["m1"][0] == "void" and "uppskjuten" in sc["m1"][1]
    man = tmp_path / "man.json"
    man.write_text(json.dumps({"_hur": "x", "m2": {"resultat": "1–0"}, "m3": {"void": "inställd"}}), encoding="utf-8")
    sc.update(sides.manual_scores(man))
    assert sc["m2"] == (1, 0) and sc["m3"] == ("void", "inställd (manuell rättning)")
    sides.settle(lg, sc)
    assert lg.bets[0]["status"] == "struken" and lg.bets[0]["resultat_enheter"] == 0.0 and lg.bets[0]["struken_orsak"]
    assert lg.bets[1]["status"] == "vunnen" and lg.bets[1]["utfall"] == "1–0"   # under 2,5 vid 1–0


def test_repo_manual_file_parses():
    assert sides.manual_scores()["k1029826151"] == (1, 0)
    assert sides.manual_scores()["k1029469540"][0] == "void"


def test_alt_line_needs_main_line_value(tmp_path):
    """14/12: alternativ linje (U1.5, Ö4.5) spelas bara om huvudlinjen har värde åt samma håll."""
    alt_k, main_k = ("total", 3.5, "over"), ("total", 2.5, "over")
    pin = {alt_k: (0.36, 20000, True), main_k: (0.50, 20000, False)}
    # huvudlinjen utan värde (1.90 x 0.50 = -5 %) -> alt-linjen spärras trots +8 % edge
    r, _ = _eval({alt_k: 3.00, main_k: 1.90}, pin, tmp_path)
    assert any("huvudlinjen saknar värde" in x for x in r[alt_k]["reasons"])
    # huvudlinjen med värde (2.06 x 0.50 = +3 %) -> spärren släpper
    r, _ = _eval({alt_k: 3.00, main_k: 2.06}, pin, tmp_path)
    assert not any("huvudlinjen" in x for x in r[alt_k]["reasons"])
    # huvudlinjen saknas hos Kambi -> spärras (värdet kan inte bekräftas)
    r, _ = _eval({alt_k: 3.00}, pin, tmp_path)
    assert any("huvudlinjen saknar värde" in x for x in r[alt_k]["reasons"])
    # värde på motsatt sida räknas inte
    under = ("total", 2.5, "under")
    pin2 = {**pin, under: (0.50, 20000, False)}
    r, _ = _eval({alt_k: 3.00, main_k: 1.90, under: 2.20}, pin2, tmp_path)
    assert any("huvudlinjen saknar värde" in x for x in r[alt_k]["reasons"])
    # orimlig edge på huvudlinjen (2.40 x 0.50 = +20 % > tak 10 %) låser inte upp alt-linjen
    r, _ = _eval({alt_k: 3.00, main_k: 2.40}, pin, tmp_path)
    assert any("huvudlinjen saknar värde" in x for x in r[alt_k]["reasons"])


def test_alt_line_rule_can_be_turned_off(tmp_path):
    alt_k = ("total", 3.5, "over")
    h = sides.History(tmp_path / "h.json")
    x = sides.evaluate(EVD, {"unibet": {alt_k: 3.00}}, {alt_k: (0.36, 20000, True)},
                       dict(S, sides_alt_requires_main=False), h, 0, {"unibet"})[0]
    assert not any("huvudlinjen" in r for r in x["reasons"])


def test_nba_sides_markets_setting():
    from propsbot import nba_sides
    assert "spread" not in nba_sides._settings({"nba_sides_markets": ["ml", "game_total"]})["sides_markets"]
    assert "spread" in nba_sides._settings({})["sides_markets"]
