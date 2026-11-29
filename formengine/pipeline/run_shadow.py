"""CLI: kör en shadow-cykel mot riktig data för NBA, fotboll och hockey
(Paf/Svenska Spel/ATG + ESPN).

    python -m formengine.pipeline.run_shadow

Skriver ENDAST till den lokala shadow-loggen (standard: shadow_output/,
styrbart med --output) och skickar [SHADOW]-notiser via ntfy till en EGEN
topic (`formengine_shadow_ntfy_topic` i settings.json) - aldrig den skarpa
`ntfy_topic` eller Telegram-chattarna. Om ingen shadow-topic är satt
skrivs notiserna bara till stdout. Rör aldrig `data`-grenen eller
`bevaka.yml`. Se docs/PLAN.md Fas 5.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

from ..adapters.espn import EspnAdapter
from ..adapters.http import JsonClient
from ..adapters.kambi import KambiAdapter
from ..reporting.shadow_log import ShadowLogger
from ..staking.config import load_staking_config
from . import live_football, live_hockey, live_nba
from .engine import run_shadow_cycle

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BANKROLL = 1000.0


def load_settings(path: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def make_ntfy_sender(topic: str):
    def send(message: str) -> None:
        if not topic:
            print(message)
            return
        try:
            req = urllib.request.Request(
                f"https://ntfy.sh/{topic}", data=message.encode("utf-8"),
                headers={"Title": "Formmotorn (shadow)"},
            )
            urllib.request.urlopen(req, timeout=10)
        except (urllib.error.URLError, OSError) as exc:
            print(f"[shadow-notify] kunde inte skicka: {exc}", file=sys.stderr)
    return send


def run(settings_path: Path, output_dir: Path) -> int:
    settings = load_settings(settings_path)
    staking_config = load_staking_config(settings)
    bankroll = float(settings.get("bankroll", DEFAULT_BANKROLL))
    shadow_topic = settings.get("formengine_shadow_ntfy_topic", "")

    kambi_client = JsonClient(cache_dir=REPO_ROOT / ".cache_formengine_kambi", ttl_s=120.0)
    espn_client = JsonClient(cache_dir=REPO_ROOT / ".cache_formengine_espn", ttl_s=1800.0)
    kambi = KambiAdapter(fetch=kambi_client.get)
    espn = EspnAdapter(fetch=espn_client.get)

    logger = ShadowLogger(output_dir)
    sender = make_ntfy_sender(shadow_topic)

    total_games = 0
    total_staked = 0
    # Fotboll kräver espn för liga-shard-filtreringen (live_football.py) -
    # övriga sporter bygger matchlistan av kambi ensamt.
    games_builders = {
        "NBA": lambda: live_nba.build_games_provider(kambi)(),
        "hockey": lambda: live_hockey.build_games_provider(kambi)(),
        "fotboll": lambda: live_football.build_games_provider(kambi, espn)(),
    }
    # Fotboll sist: även med liga-rotation (se live_football.py) är den
    # klart dyrast i nätverkstid. NBA/hockey ska alltid hinna klart även om
    # fotboll blir avbruten av CI-tidsgränsen (hände på riktigt 29/11, se
    # formengine_shadow.yml).
    for sport_name, live in (("NBA", live_nba), ("hockey", live_hockey), ("fotboll", live_football)):
        try:
            games = games_builders[sport_name]()
            props_provider = live.build_props_provider(kambi)
            logs_provider, minutes_provider = live.build_logs_and_minutes(espn, games)
            injury_provider = live.build_injury_provider(espn)

            staked = run_shadow_cycle(
                games_provider=lambda games=games: games,
                props_provider=props_provider,
                logs_provider=logs_provider,
                injury_provider=injury_provider,
                minutes_provider=minutes_provider,
                shadow_logger=logger,
                shadow_sender=sender,
                bankroll=bankroll,
                staking_config=staking_config,
            )
        except Exception as exc:
            print(f"[run_shadow] {sport_name}: hela cykeln misslyckades ({exc})", file=sys.stderr)
            continue
        total_games += len(games)
        total_staked += len(staked)
        print(f"[run_shadow] {sport_name}: {len(games)} matcher, {len(staked)} singlar föreslagna.")

    print(f"Shadow-cykel klar: {total_games} matcher totalt, {total_staked} singlar föreslagna totalt "
          f"(loggat i {output_dir}).")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--settings", type=Path, default=REPO_ROOT / "settings.json")
    parser.add_argument("--output", type=Path, default=REPO_ROOT / "shadow_output")
    args = parser.parse_args(argv)
    return run(args.settings, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
