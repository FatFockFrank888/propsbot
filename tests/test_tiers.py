import json
import time

from propsbot.tiers import classify, cfg, run, units_for

C = cfg({})


def bet(**kw):
    b = {"key": "k1", "match_id": "m1", "spelare_id": "p1", "spelare": "X", "marknad": "points", "linje": 20.5,
         "sida": "over", "odds": 2.0, "edge": 0.07, "stopp": "", "bokford": time.time(), "avspark": time.time() + 7200,
         "match": "A – B", "bolag": "unibet", "spela_fran": 1.9, "status": "öppen", "pin_stang_p": 0.53,
         "insats_pct": 0.002, "sannolikhet": 0.535}
    b.update(kw)
    return b


def test_levels():
    assert classify(bet(), "live", "nba", C)[0] == "A"
    assert classify(bet(), "spel", "nba", C)[0] == "B"                 # NBA: A kräver LIVE-kraven
    assert classify(bet(pin_stang_p=None), "live", "nba", C)[0] == "C"  # ingen skarp referens
    assert classify(bet(odds=1.50), "live", "nba", C)[0] == "C"         # under B:s golv 1,60
    assert classify(bet(odds=4.5), "spel", "fotboll", C)[0] == "B"      # över A:s tak 3,50
    assert classify(bet(edge=0.03), "live", "nba", C)[0] is None
    assert classify(bet(stopp="skadelista: out (ESPN)"), "skugga", "nba", C)[0] is None
    assert classify(bet(stopp="skadelista: questionable (ESPN) – kolla före start"), "live", "nba", C)[0] == "A"
    assert classify(bet(stopp="sharp money mot oss: referensen har rört sig -2.5 enheter"), "skugga", "nba", C)[0] is None
    assert classify(bet(stopp="oddset har fallit 4.0% från 2.08 – för sent"), "skugga", "nba", C)[0] == "C"


def test_units():
    assert units_for(bet(edge=0.06), C) == 1
    assert units_for(bet(edge=0.10), C) == 2
    assert units_for(bet(edge=0.13, stopp="sharp money med oss: referensen +2.0 enheter"), C) == 3
    assert units_for(bet(edge=0.13), C) == 2                           # maxbet kräver sharp money med oss
    assert units_for(bet(edge=0.22, stopp="sharp money med oss"), C) == 2   # orimligt hög edge: aldrig maxbet


def test_run_upgrade_settle_no_caps(tmp_path):
    now = time.time()
    skugga = [bet(key="s1", odds=1.5, bokford=now - 600)]                 # C först
    live = [bet(key="l1", linje=21.5, bokford=now - 60, edge=0.10, sannolikhet=0.55)]  # sedan A på samma spelare
    spel = [bet(key="b%d" % i, match_id="m%d" % (i + 2), spelare_id="q%d" % i, bokford=now - 30, edge=0.10,
                sannolikhet=0.55) for i in range(6)]                       # B: 3u styck, inga tak -> alla 6 spelas
    (tmp_path / "nba_skugga_v2.json").write_text(json.dumps(skugga), encoding="utf-8")
    (tmp_path / "nba_live.json").write_text(json.dumps(live), encoding="utf-8")
    (tmp_path / "nba_bokforing_v2.json").write_text(json.dumps(live + spel), encoding="utf-8")
    sent = []
    import propsbot.notify as nt
    orig = nt.send
    nt.send = lambda *a, **k: sent.append(a) or True
    try:
        res = run(tmp_path, {"ntfy_topic": "t", "parlay_on": False}, notify=True, log=lambda *_: None)
    finally:
        nt.send = orig
    bets = {b["kalla_key"]: b for b in res["book"].bets}
    assert "s1" not in bets and bets["l1"]["tier"] == "A" and bets["l1"]["uppgraderad_fran"] == "C"
    assert len(sent) == 7 and bets["l1"]["notis"]                     # A + 6 B (notis för A och B sedan 18/11)
    assert sum(x[1].startswith("A · ") for x in sent) == 1 and sum(x[1].startswith("B · ") for x in sent) == 6   # format 2 (15/12)
    b_played = [b for b in res["book"].bets if b["tier"] == "B" and b["spelad"]]
    assert len(b_played) == 6 and not any(b.get("tak") for b in res["book"].bets)
    # rättning från källan
    live[0].update(status="vunnen", resultat_enheter=0.002, avspark=now - 10)
    (tmp_path / "nba_live.json").write_text(json.dumps(live), encoding="utf-8")
    res = run(tmp_path, {}, notify=False, log=lambda *_: None)
    a = next(b for b in res["book"].bets if b["kalla_key"] == "l1")
    assert a["status"] == "vunnen" and a["resultat_u"] == 3.0        # 3u (kelly-tak, mid-tak utan maxbet), odds 2,0
    assert len(res["book"].bets) == 7                                   # ingenting bokas om
    assert (tmp_path / "site" / "tiers.json").exists()


def test_tier_rows_in_csv(tmp_path):
    import csv
    from propsbot.workbook import write_csv_exports
    now = time.time()
    (tmp_path / "tiers.json").write_text(json.dumps({"bets": [
        dict(bet(), tier="A", sport="nba", units=2, status="vunnen", resultat_u=2.0, avspark=now - 3600),
        dict(bet(spelare_id="p2"), tier="C", sport="fotboll", units=1, status="öppen")]}), encoding="utf-8")
    write_csv_exports(tmp_path, tmp_path / "csv")
    summ = list(csv.DictReader(open(tmp_path / "csv" / "sammanfattning.csv", encoding="utf-8")))
    assert [(r["Sport"], r["Typ"]) for r in summ] == [("Fotboll", "C Tier"), ("NBA", "A Tier")]
    assert summ[1]["Resultat (u)"] == "2.0" and summ[1]["Insats (u)"] == "2.0"
    nba = list(csv.DictReader(open(tmp_path / "csv" / "nba.csv", encoding="utf-8")))
    assert nba[0]["Typ"] == "A Tier"


def test_tier_stats_csv(tmp_path):
    import csv
    from propsbot.workbook import write_csv_exports
    now = time.time()
    (tmp_path / "tiers.json").write_text(json.dumps({"bets": [
        dict(bet(), tier="A", sport="nba", units=2, status="vunnen", resultat_u=2.0, avspark=now - 3600),
        dict(bet(spelare_id="p2", odds=1.7), tier="B", sport="nba", units=1, status="förlorad", resultat_u=-1.0,
             avspark=now - 3600),
        dict(bet(spelare_id="p3"), tier="C", sport="fotboll", units=1, status="öppen")]}), encoding="utf-8")
    write_csv_exports(tmp_path, tmp_path / "csv")
    rd = lambda n: list(csv.DictReader(open(tmp_path / "csv" / n, encoding="utf-8")))
    nk = {(r["Sport"], r["Nivå"]): r for r in rd("tier_nyckeltal.csv")}
    assert nk[("Alla", "A+B")]["Resultat (u)"] == "1.0" and nk[("Alla", "A+B")]["ROI %"] == "33.3"
    assert nk[("Alla", "C Tier")]["Öppna"] == "1" and nk[("Fotboll", "A+B")]["Spel"] == "0"
    st = {(r["Dimension"], r["Grupp"]): r for r in rd("tier_stats.csv")}
    assert st[("Insats", "2u")]["A res (u)"] == "2.0" and st[("Odds", "1.60–1.99")]["B res (u)"] == "-1.0"
    kurva = rd("tier_kurva.csv")
    assert kurva[0]["A+B"] == "0.0" and kurva[-1]["A+B"] == "1.0" and kurva[-1]["C Tier"] == "0.0"
    assert rd("tier_vecka.csv")[0]["A Tier"] == "2.0"


def test_market_off_caps_at_c():
    """15/12: avstängda marknader blir högst C – inga notiser för t.ex. NBA-returer från skuggspel."""
    from propsbot.tiers import cfg
    c = cfg({"nba_play_markets": ["points"], "nba_sides_markets": ["ml"], "sides_markets": ["1x2"],
             "corners_enabled": False, "football_markets": []})
    assert classify(bet(), "live", "nba", c)[0] == "A"                          # points är på
    t, why = classify(bet(marknad="rebounds"), "skugga", "nba", c)
    assert t == "C" and "avstängd" in why[0]
    assert classify(bet(marknad="spread", spelare_id="match"), "spel", "nba", c)[0] == "C"
    assert classify(bet(marknad="ml", spelare_id="match"), "spel", "nba", c)[0] in ("A", "B")
    assert classify(bet(marknad="corners", spelare_id="hörnor"), "spel", "fotboll", c)[0] == "C"
    assert classify(bet(marknad="total", spelare_id="match"), "spel", "fotboll", c)[0] == "C"
    assert classify(bet(marknad="1x2", spelare_id="match"), "spel", "fotboll", c)[0] in ("A", "B")
    assert classify(bet(marknad="shots_on_target"), "spel", "fotboll", c)[0] == "C"
    assert classify(bet(marknad="rebounds"), "skugga", "nba", C)[0] == "B"     # utan inställning: på


def test_football_own_edge_floor():
    """21/12: fotboll når C och B från 3 % edge; NBA behåller 4 % / 5 %."""
    from propsbot import tiers
    c = tiers.cfg({"tier_fotboll_c_min_edge": 0.03, "tier_fotboll_b_min_edge": 0.03})
    b = {"edge": 0.035, "odds": 2.10, "pin_p": 0.49, "pin_stang_p": 0.49, "marknad": "1x2", "spelare_id": "match"}
    assert tiers.classify(b, "skugga", "fotboll", c)[0] == "B"
    assert tiers.classify(b, "skugga", "nba", c)[0] is None
    assert tiers.krav_edge(b, "B", "skugga", "fotboll", c) == 0.03
    assert tiers.krav_edge(b, "B", "skugga", "nba", c) == 0.05
    assert tiers.classify({**b, "edge": 0.025}, "skugga", "fotboll", c)[0] is None
    assert tiers.classify(b, "skugga", "fotboll", tiers.cfg({}))[0] is None      # utan inställning: som förut
    ca = tiers.cfg({"tier_fotboll_c_min_edge": 0.03, "tier_fotboll_b_min_edge": 0.03, "tier_fotboll_a_min_edge": 0.05})
    assert tiers.classify(b, "spel", "fotboll", ca) == ("B", ["edge 3.5% < A 5%"])            # 3–5 %: B
    assert tiers.classify({**b, "edge": 0.06}, "spel", "fotboll", ca)[0] == "A"              # 5 % och uppåt: A
    assert tiers.classify(b, "spel", "nba", ca)[0] is None                                    # NBA: 3,5 % når inte ens C
    assert tiers.krav_edge({**b, "edge": 0.06}, "A", "spel", "fotboll", ca) >= 0.05          # spela från för A mot 5 %
