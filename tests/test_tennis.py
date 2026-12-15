"""Tennis i skuggläge (15/12): ihopparning, edge, bokföring, stängning, rättning. Inget nätverk."""
import json
import time
from datetime import datetime, timezone

from propsbot import tennis
from propsbot.ledger import Ledger

NOW = 1_800_000_000.0


def iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def kambi_raw(o1=2.30, o2=1.65, start=NOW + 3600, path=("Tennis", "ATP", "Brisbane"), home="Carlos Alcaraz",
              away="Jannik Sinner", state="NOT_STARTED"):
    return {"events": [{"event": {"id": 1, "homeName": home, "awayName": away, "start": iso(start), "state": state,
                                  "path": [{"englishName": p} for p in path]},
                        "betOffers": [{"criterion": {"englishLabel": "Match Odds"}, "outcomes": [
                            {"type": "OT_ONE", "odds": int(o1 * 1000), "status": "OPEN"},
                            {"type": "OT_TWO", "odds": int(o2 * 1000), "status": "OPEN"}]}]}]}


def pin_data(home="Jannik Sinner", away="Carlos Alcaraz", ph=-200, pa=+170, start=NOW + 3600, league="ATP Brisbane - R1"):
    lg = {"id": 7, "name": league}
    mus = {7: [{"id": 99, "type": "matchup", "startTime": iso(start),
                "participants": [{"alignment": "home", "name": home}, {"alignment": "away", "name": away}]}]}
    mks = {7: [{"type": "moneyline", "period": 0, "matchupId": 99, "status": "open",
                "prices": [{"designation": "home", "price": ph}, {"designation": "away", "price": pa}]}]}
    return [lg], mus, mks


C = tennis.cfg({})


def test_same_player_order_and_initial():
    assert tennis.same_player("Yanan Hou", "Hou Yanan")
    assert tennis.same_player("C. Alcaraz", "Carlos Alcaraz")
    assert tennis.same_player("Stan Wawrinka", "Stan Wawrinka")
    assert not tennis.same_player("Carlos Alcaraz", "Jannik Sinner")


def test_filters_tour_doubles_started_and_itf():
    assert len(tennis.kambi_matches(kambi_raw(), "paf", NOW, C)) == 1
    assert not tennis.kambi_matches(kambi_raw(path=("Tennis", "ITF Men", "Monastir")), "paf", NOW, C)
    assert not tennis.kambi_matches(kambi_raw(path=("Tennis", "Challenger", "X")), "paf", NOW, C)
    assert not tennis.kambi_matches(kambi_raw(home="A / B"), "paf", NOW, C)
    assert not tennis.kambi_matches(kambi_raw(state="STARTED"), "paf", NOW, C)
    assert not tennis.kambi_matches(kambi_raw(start=NOW + 48 * 3600), "paf", NOW, C)


def test_pair_flipped_and_edge():
    kms = tennis.kambi_matches(kambi_raw(), "paf", NOW, C)
    pins = tennis.pin_matches(*pin_data(), NOW, C)
    assert len(pins) == 1 and abs(sum(pins[0]["p"]) - 1) < 1e-9          # utan marginal
    cands, unpaired = tennis.evaluate(kms, pins, C)
    assert unpaired == 0 and len(cands) == 2
    alc = next(x for x in cands if x["spelare"] == "Carlos Alcaraz")
    # Pinnacle: Sinner hemma -200, Alcaraz borta +170 -> Alcaraz ~0,365 efter devig; Kambi 2,30 efter devig
    p_alc = (1 / 2.70) / (1 / 1.5 + 1 / 2.70)
    assert abs(alc["p"] - p_alc) < 1e-9 and abs(alc["edge"] - (p_alc * 2.30 - 1)) < 1e-9


def test_record_one_per_match_within_edge(tmp_path):
    lg = Ledger(tmp_path / tennis.FILE)
    kms = tennis.kambi_matches(kambi_raw(o1=3.10, o2=1.40), "paf", NOW, C)      # Alcaraz 3,10 mot p ~0,357
    pins = tennis.pin_matches(*pin_data(), NOW, C)
    cands, _ = tennis.evaluate(kms, pins, C)
    new = tennis.record(lg, cands, C, NOW)
    assert len(new) == 1 and new[0]["spelare"] == "Carlos Alcaraz" and new[0]["sida"] == "home"
    assert new[0]["stopp"] == "skuggläge (tennis)" and new[0]["sport"] == "tennis"
    assert tennis.record(lg, cands, C, NOW + 60) == []                          # inte två gånger
    # orimlig edge (över taket) bokförs inte
    lg2 = Ledger(tmp_path / "x.json")
    kms2 = tennis.kambi_matches(kambi_raw(o1=6.0, o2=1.10), "paf", NOW, C)
    assert tennis.record(lg2, tennis.evaluate(kms2, pins, C)[0], C, NOW) == []


def test_closing_and_settle(tmp_path):
    lg = Ledger(tmp_path / tennis.FILE)
    pins = tennis.pin_matches(*pin_data(), NOW, C)
    cands, _ = tennis.evaluate(tennis.kambi_matches(kambi_raw(o1=3.10, o2=1.40), "paf", NOW, C), pins, C)
    b = tennis.record(lg, cands, C, NOW)[0]
    pins2 = tennis.pin_matches(*pin_data(ph=-170, pa=+150), NOW + 1800, C)     # Alcaraz kortare -> bra CLV
    kms2 = tennis.kambi_matches(kambi_raw(o1=2.80, o2=1.45), "paf", NOW + 1800, C)
    # ett annat bolag med bättre odds och omvänd spelarordning får inte ändra paf-stängningen
    kms2 += tennis.kambi_matches(kambi_raw(o1=1.40, o2=3.30, home="Jannik Sinner", away="Carlos Alcaraz"), "atg",
                                 NOW + 1800, C)
    cands2, _ = tennis.evaluate(kms2, pins2, C)
    tennis.update_closing(lg, cands2, NOW + 1800, kms2)
    assert abs(b["pin_stang_p"] - (1 / 2.5) / (1 / 2.5 + 1 / (1 + 100 / 170))) < 1e-9   # Alcaraz, inte Sinner
    assert b["stangning"] == 2.80 and b["pin_stang_p"] > b["pin_p"]
    board = {"events": [{"groupings": [{"competitions": [{
        "startDate": iso(NOW + 3600), "status": {"type": {"completed": True, "name": "STATUS_FINAL", "detail": "Final"}},
        "competitors": [{"athlete": {"displayName": "Jannik Sinner"}, "winner": False},
                        {"athlete": {"displayName": "Carlos Alcaraz"}, "winner": True}]}]}]}]}
    log = tennis.settle(lg, tennis.espn_results([board]))
    assert b["status"] == "vunnen" and abs(b["resultat_enheter"] - (3.10 - 1) * 0.01) < 1e-12 and log
    sm = tennis.summary(lg)
    assert sm["avgjorda"] == 1 and sm["roi"] > 0 and sm["clv_pp"] > 0


def test_retired_is_void(tmp_path):
    lg = Ledger(tmp_path / tennis.FILE)
    pins = tennis.pin_matches(*pin_data(), NOW, C)
    cands, _ = tennis.evaluate(tennis.kambi_matches(kambi_raw(o1=3.10, o2=1.40), "paf", NOW, C), pins, C)
    b = tennis.record(lg, cands, C, NOW)[0]
    board = {"events": [{"competitions": [{
        "date": iso(NOW + 3600), "status": {"type": {"completed": True, "name": "STATUS_RETIRED", "description": "Retired"}},
        "competitors": [{"athlete": {"displayName": "Carlos Alcaraz"}, "winner": False},
                        {"athlete": {"displayName": "Jannik Sinner"}, "winner": True}]}]}]}
    tennis.settle(lg, tennis.espn_results([board]))
    assert b["status"] == "struken" and b["resultat_enheter"] == 0.0


def test_run_offline(tmp_path):
    class FakeClient:
        def get(self, url, params=None, ttl=None):
            lg, mus, mks = pin_data()
            if url.endswith("/sports/33/leagues"):
                return lg
            if url.endswith("/matchups"):
                return mus[7]
            if url.endswith("/markets/straight"):
                return mks[7]
            return None

    class FakePin:
        c = FakeClient()

    class FakeKambi:
        def _get(self, off, path, params=None):
            return kambi_raw(o1=3.10, o2=1.40)

    lines = []
    res = tennis.run(tmp_path, {"kambi_offerings": {"paf": "paf", "ubse": "unibet"}, "playable_books": ["paf"]},
                     log=lines.append, kambi=FakeKambi(), pinnacle=FakePin(), espn_get=lambda u: {}, now=NOW)
    assert len(res["new"]) == 1 and res["unpaired"] == 0
    assert (tmp_path / tennis.FILE).exists() and (tmp_path / "site" / "tennis.json").exists()
    assert json.loads((tmp_path / "site" / "tennis.json").read_text(encoding="utf-8"))["sammanfattning"]["oppna"] == 1
    assert any("Tennis (skugga)" in x for x in lines)
    assert tennis.run(tmp_path, {"tennis_on": False}) == {}


def test_csv_written(tmp_path):
    test_run_offline(tmp_path)
    rows = (tmp_path / "site" / "csv" / "tennis.csv").read_text(encoding="utf-8").splitlines()
    assert rows[0].startswith("Bokförd,Start,Turnering") and len(rows) == 2


def test_missing_start_does_not_crash():
    raw = kambi_raw()
    raw["events"][0]["event"]["start"] = None
    assert tennis.kambi_matches(raw, "paf", NOW, C) == []
    board = {"events": [{"competitions": [{"status": {"type": {"completed": True, "name": "STATUS_FINAL"}},
                                           "competitors": [{"athlete": {"displayName": "A B"}, "winner": True},
                                                           {"athlete": {"displayName": "C D"}, "winner": False}]}]}]}
    assert tennis.espn_results([board]) == []
