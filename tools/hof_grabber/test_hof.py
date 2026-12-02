import os, sys, threading, time
sys.path.insert(0, os.path.dirname(__file__))
from parser import parse_line
from tail import follow

A = "Fat Fock Frank"
HOF = "2026-12-02 14:31:07 [Globals] [] Fat Fock Frank killed a creature (Atrox Young) with a value of 1,234 PED! A record has been added to the Hall of Fame!"
GLOB = "2026-12-02 14:31:07 [Globals] [] Fat Fock Frank killed a creature (Atrox) with a value of 75 PED!"
OTHER = "2026-12-02 14:31:07 [Globals] [] Någon Annan killed a creature (Atrox) with a value of 2000 PED! A record has been added to the Hall of Fame!"


def test_hof_matches_and_value():
    ev = parse_line(HOF, A)
    assert ev and ev.kind == "hof" and ev.value_ped == 1234.0


def test_plain_global_ignored_by_default():
    assert parse_line(GLOB, A) is None
    assert parse_line(GLOB, A, ("hof", "global")).kind == "global"


def test_other_avatar_ignored():
    assert parse_line(OTHER, A) is None


def test_tail_gets_only_new_lines_and_survives_truncate(tmp_path):
    p = tmp_path / "chat.log"
    p.write_text("gammal rad\n")
    got, stop = [], threading.Event()
    t = threading.Thread(target=lambda: [got.append(l) for l in follow(str(p), 0.02, stop.is_set)], daemon=True)
    t.start(); time.sleep(0.2)
    with open(p, "a") as f: f.write("ny1\n")
    time.sleep(0.2)
    p.write_text("ny2\n")          # trunkering/rotation
    time.sleep(0.4); stop.set()
    assert got[0] == "ny1\n" and "ny2\n" in got and "gammal rad\n" not in got
