"""Skärmfångst med ringbuffert. Använder dxcam (Desktop Duplication) -> fungerar mot de flesta
fullscreen-spel på Windows. Faller tillbaka på mss. Faller inte tillbaka tyst: svart bild varnas."""
import collections
import threading
import time


class Grabber:
    def __init__(self, fps=2.0, buffer_seconds=8.0, monitor=0):
        self.interval = 1.0 / fps
        self.buf = collections.deque(maxlen=max(4, int(buffer_seconds * fps)))
        self.lock = threading.Lock()
        self._stop = threading.Event()
        self.backend = None
        self.black_warned = False
        self._init_backend(monitor)

    def _init_backend(self, monitor):
        try:
            import dxcam
            self._cam = dxcam.create(output_idx=monitor, output_color="RGB")
            self.backend = "dxcam"
            return
        except Exception as e:  # ImportError eller ingen DXGI
            print(f"[capture] dxcam ej tillgängligt ({e}); försöker mss")
        import mss
        self._mss = mss.mss()
        self._mon = self._mss.monitors[monitor + 1]
        self.backend = "mss"

    def _grab(self):
        if self.backend == "dxcam":
            return self._cam.grab()          # None om skärmen inte ändrats
        import numpy as np
        shot = self._mss.grab(self._mon)
        return np.asarray(shot)[:, :, [2, 1, 0]]  # BGRA -> RGB

    def start(self):
        threading.Thread(target=self._loop, daemon=True).start()

    def stop(self):
        self._stop.set()

    def _loop(self):
        last = None
        while not self._stop.is_set():
            t0 = time.time()
            try:
                f = self._grab()
            except Exception as e:
                print(f"[capture] fel: {e}")
                f = None
            if f is None:
                f = last
            if f is not None:
                last = f
                if not self.black_warned and f.mean() < 1.5:
                    self.black_warned = True
                    print("[capture] VARNING: bilden är svart. Kör spelet i fullscreen-fönster "
                          "(borderless) eller se README om exklusivt fullscreen.")
                with self.lock:
                    self.buf.append((t0, f))
            time.sleep(max(0.0, self.interval - (time.time() - t0)))

    def window(self, t_from, t_to):
        with self.lock:
            return [(t, f) for t, f in self.buf if t_from <= t <= t_to]
