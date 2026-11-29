"""Generisk, cachad HTTP-hämtning för formengine-adaptrar.

Ren infrastruktur - inget sport- eller bolagsspecifikt här. Alla svar
cachas till disk så att adaptrarnas egna tester aldrig behöver nätet:
testerna injicerar en egen `fetch`-funktion istället för en JsonClient.
"""
from __future__ import annotations

import hashlib
import json
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/130.0 Safari/537.36"
)


class FetchError(RuntimeError):
    """Nätverks- eller parsningsfel vid hämtning. Sväljs aldrig tyst."""


class JsonClient:
    """Cachad, artig JSON-hämtning med omförsök. `get` matchar signaturen
    `(url, params) -> dict | None` som adaptrarna förväntar sig."""

    def __init__(
        self,
        cache_dir: str | Path = ".cache_formengine",
        ttl_s: float = 120.0,
        min_interval_s: float = 0.35,
        headers: dict | None = None,
    ) -> None:
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.ttl_s = ttl_s
        self.min_interval_s = min_interval_s
        self.headers = {"User-Agent": USER_AGENT, "Accept": "application/json", **(headers or {})}
        self._last_request_ts = 0.0
        self._rate_lock = threading.Lock()
        self.call_count = 0
        self.errors: list[str] = []

    def get(self, url: str, params: dict | None = None, ttl: float | None = None):
        if params:
            url = f"{url}?{urllib.parse.urlencode(params)}"
        cache_file = self.cache_dir / f"{hashlib.sha1(url.encode()).hexdigest()}.json"
        effective_ttl = self.ttl_s if ttl is None else ttl
        if cache_file.exists() and time.time() - cache_file.stat().st_mtime < effective_ttl:
            return json.loads(cache_file.read_text(encoding="utf-8"))

        for attempt in range(3):
            # Låset gäller bara SPACING av anropsstarter (artighet mot Kambi/
            # ESPN), inte hela request/response-tiden - annars går flera
            # trådars poäng (overlappa nätverkslatens) förlorad. En riktig
            # shadow-körning 29/11 tog >25 min rent sekventiellt för fotboll
            # (Kambi "football/all" = alla ligor globalt); flera trådar som
            # ändå respekterar samma min_interval_s löser det utan att
            # hamra bolagens API:er hårdare än tidigare.
            with self._rate_lock:
                wait = self.min_interval_s - (time.time() - self._last_request_ts)
                if wait > 0:
                    time.sleep(wait)
                self._last_request_ts = time.time()
            try:
                request = urllib.request.Request(url, headers=self.headers)
                with urllib.request.urlopen(request, timeout=20) as response:
                    body = response.read().decode("utf-8")
                self.call_count += 1
                data = json.loads(body)
                cache_file.write_text(body, encoding="utf-8")
                return data
            except urllib.error.HTTPError as exc:
                if exc.code in (403, 429, 500, 502, 503) and attempt < 2:
                    time.sleep(3 * (attempt + 1))
                    continue
                if exc.code == 404:
                    return None
                message = f"HTTP {exc.code} for {url.split('?')[0]}"
                self.errors.append(message)
                raise FetchError(message) from exc
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
                if attempt < 2:
                    time.sleep(2 * (attempt + 1))
                    continue
                message = f"{type(exc).__name__} for {url.split('?')[0]}: {exc}"
                self.errors.append(message)
                raise FetchError(message) from exc
        raise FetchError(f"gave up: {url}")
