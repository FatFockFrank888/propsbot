"""HOF-screenshot-grabber för Entropia Universe.
Tailar chat.log, och när din avatar får en HOF sparas bilder från några sekunder före till efter.

Användning:
  python hof_grabber.py             # kör
  python hof_grabber.py --test-capture   # sparar en testbild efter 5 s (alt-tabba in i spelet!)
  python hof_grabber.py --learn     # skriver ut alla Globals-rader med ditt namn (för att verifiera format)
"""
import argparse
import csv
import json
import os
import sys
import threading
import time
from datetime import datetime

from parser import parse_line
from tail import follow

HERE = os.path.dirname(os.path.abspath(__file__))


def load_config():
    with open(os.path.join(HERE, "config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    for k in ("chat_log", "output_dir"):
        cfg[k] = os.path.expandvars(os.path.expanduser(cfg[k]))
    return cfg


def save_frames(frames, outdir):
    from PIL import Image
    os.makedirs(outdir, exist_ok=True)
    paths = []
    for i, (_, arr) in enumerate(frames, 1):
        p = os.path.join(outdir, f"{i:02d}.png")
        Image.fromarray(arr).save(p, compress_level=1)
        paths.append(p)
    return paths


def handle_event(ev, grabber, cfg, t_trigger):
    time.sleep(cfg["post_seconds"])
    frames = grabber.window(t_trigger - cfg["pre_seconds"], t_trigger + cfg["post_seconds"])
    stamp = datetime.fromtimestamp(t_trigger).strftime("%Y-%m-%d_%H-%M-%S")
    val = f"{ev.value_ped:.0f}PED" if ev.value_ped is not None else "okand"
    outdir = os.path.join(cfg["output_dir"], f"{stamp}_{ev.kind.upper()}_{val}")
    paths = save_frames(frames, outdir)
    with open(os.path.join(cfg["output_dir"], "hof_log.csv"), "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([stamp, ev.kind, ev.value_ped, outdir, len(paths), ev.raw])
    print(f"[{stamp}] {ev.kind.upper()} {val}: {len(paths)} bilder -> {outdir}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test-capture", action="store_true")
    ap.add_argument("--learn", action="store_true")
    args = ap.parse_args()
    cfg = load_config()
    os.makedirs(cfg["output_dir"], exist_ok=True)

    if args.learn:
        print(f"Läser {cfg['chat_log']} - tryck Ctrl+C för att sluta")
        for line in follow(cfg["chat_log"]):
            if "[global" in line.lower() and cfg["avatar"].lower() in line.lower():
                print(line.rstrip())
        return

    from capture import Grabber
    g = Grabber(cfg["fps"], cfg["pre_seconds"] + cfg["post_seconds"] + 4, cfg.get("monitor", 0))
    g.start()
    print(f"Capture: {g.backend}")

    if args.test_capture:
        print("Alt-tabba in i spelet, bild tas om 5 s...")
        time.sleep(5)
        t = time.time()
        frames = g.window(t - 1.5, t)[-1:]
        print(save_frames(frames, os.path.join(cfg["output_dir"], "test")))
        print(f"Medelljusstyrka: {frames[0][1].mean():.1f} (nära 0 = svart bild = problem)")
        return

    print(f"Väntar på {cfg['triggers']} för '{cfg['avatar']}' i {cfg['chat_log']}")
    last = 0.0
    for line in follow(cfg["chat_log"]):
        ev = parse_line(line, cfg["avatar"], cfg["triggers"])
        if not ev:
            continue
        now = time.time()
        if now - last < cfg["cooldown_seconds"]:
            continue
        last = now
        threading.Thread(target=handle_event, args=(ev, g, cfg, now), daemon=True).start()


if __name__ == "__main__":
    sys.exit(main())
