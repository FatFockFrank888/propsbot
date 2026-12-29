import json
import time

from propsbot.tiers import cfg, markera_topp, stake_kr, kr_to_units
from tools.aterstall_1512 import LISTOR, aterstall

C = cfg({"tier_topp": {"nba": [2, "forv_clv_pp", 4.0], "fotboll": [1, "edge", 0.04]}})
NOW = time.time()


def bet(**k):
    return {"sport": "nba", "tier": "B", "avspark": NOW + 3600, "forv_clv_pp": 5.0, "edge": 0.06, **k}


def test_topp_golv_och_tak_per_sport():
    bets = [bet(forv_clv_pp=3.9), bet(), bet(tier="C"), bet(forv_clv_pp=None), bet(avspark=NOW - 1), bet(), bet(forv_clv_pp=9.0),
            bet(sport="fotboll", forv_clv_pp=None), bet(sport="fotboll", forv_clv_pp=None), bet(avspark=NOW + 3 * 86400)]
    for i, b in enumerate(bets):
        markera_topp(b, bets[:i + 1], C, NOW)
    assert [bool(b.get("topp")) for b in bets] == [False, True, False, False, False, True, False, True, False, True]


def test_topp_av_utan_installning():
    b = bet()
    markera_topp(b, [b], cfg({}), NOW)
    assert "topp" not in b


def test_platt_insats_40_kr_ar_1u():
    c = cfg({"bankroll": 4000, "tier_stake_min_kr": 40.0, "tier_stake_mid_kr": 40.0, "tier_stake_max_kr": 40.0})
    for k in (0.0, 0.01, 0.02):
        assert stake_kr(bet(), c, k, "nba") == 40.0
    assert kr_to_units(40.0, c) == 1.0


def _lage(d, listor, tiers, mina, rows):
    d.mkdir()
    for f in LISTOR:
        (d / f).write_text(json.dumps(listor), encoding="utf-8")
    (d / "tiers.json").write_text(json.dumps(tiers), encoding="utf-8")
    (d / "mina_spel.json").write_text(json.dumps(mina), encoding="utf-8")
    (d / "benlogg_avgjorda.json").write_text(json.dumps({"cols": ["a"], "rows": rows}), encoding="utf-8")


def test_aterstall_tappar_inget_och_tal_att_koras_om(tmp_path):
    g, n = tmp_path / "g", tmp_path / "n"
    _lage(g, [{"key": "a", "id": 1}, {"key": "b", "id": 2, "odds": 2.0}],
          {"bets": [{"ident": "x", "id": 1, "status": "vunnen"}], "sedda": ["1"]},
          {"spel": {"x": {"status": "vunnen"}}, "sedda": ["m1"], "senaste_id": "gammal"}, [[1]])
    _lage(n, [{"key": "b", "id": 1, "odds": 1.9}, {"key": "c", "id": 2}],
          {"bets": [{"ident": "y", "id": 1, "status": "öppen"}], "sedda": ["2"]},
          {"spel": {"x": {"status": "öppen"}}, "sedda": ["m2"], "senaste_id": "ny"}, [[2]])
    for _ in range(2):
        aterstall(g, n)
        r = json.loads((n / LISTOR[0]).read_text(encoding="utf-8"))
        assert [(b["key"], b["id"]) for b in r] == [("a", 1), ("b", 2), ("c", 3)] and r[1]["odds"] == 2.0
        t = json.loads((n / "tiers.json").read_text(encoding="utf-8"))
        assert [(b["ident"], b["id"]) for b in t["bets"]] == [("x", 1), ("y", 2)] and t["sedda"] == ["1", "2"]
        m = json.loads((n / "mina_spel.json").read_text(encoding="utf-8"))
        assert m["spel"]["x"]["status"] == "vunnen" and m["senaste_id"] == "ny" and m["sedda"] == ["m1", "m2"]
        assert json.loads((n / "benlogg_avgjorda.json").read_text(encoding="utf-8"))["rows"] == [[1], [2]]
