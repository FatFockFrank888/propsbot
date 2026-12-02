"""Enkel tail -f som klarar att filen trunkeras/roteras. Börjar vid filens slut."""
import os
import time


def follow(path: str, poll: float = 0.2, stop=lambda: False):
    f = None
    pos = None
    ino = None
    while not stop():
        try:
            st = os.stat(path)
        except FileNotFoundError:
            time.sleep(1.0)
            continue
        if f is None or st.st_ino != ino or st.st_size < pos:
            if f:
                f.close()
            f = open(path, "r", encoding="utf-8", errors="replace")
            ino = st.st_ino
            if pos is None:            # första öppningen: hoppa till slutet
                f.seek(0, os.SEEK_END)
            # annars (rotation/trunkering): läs från början
            pos = f.tell()
        line = f.readline()
        if line and line.endswith("\n"):
            pos = f.tell()
            yield line
        else:
            if line:                   # ofullständig rad: backa och vänta
                f.seek(pos)
            time.sleep(poll)
