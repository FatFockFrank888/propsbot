# propsbot - bot för fotboll och NBA (props + sides/totals)

`python -m propsbot skanna` kör fotboll och NBA efter varandra; ett fel i en sport stoppar inte den andra. GitHub Actions
(`.github/workflows/bevaka.yml`) kör den var tionde minut. NHL togs bort 12/11 (förlorade mot Kambi). Data ligger på grenen `data`.
Webbsida: https://fatfockfrank888.github.io/propsbot/ (källa `propsbot/site.py` + `web/index.html`). Google-ark: `sheet/propsbot_ark.gs`.

## Läs före du rör ett område
| Du ska... | Läs |
|---|---|
| förstå helheten: kedjan (form -> volym -> simulator -> blandning), filtabell, fotbollsprops, sides/totals | [README.md](README.md) |
| ändra ett tal (halveringstider, krympning, vikter, edge, oddsgränser, insatser) | `propsbot/config.py` + [PARAMETRAR.md](PARAMETRAR.md) |
| NBA: utvärdering, modellversion, marknadsstatus (shadow/validated/degraded) | [GRANSKNING_NBA.md](GRANSKNING_NBA.md), `propsbot/nba_eval.py` |
| varför modellen/strategin valdes (analys 2026-11-04) | [ANALYS_2026-11-04.md](ANALYS_2026-11-04.md) |
| fotbollens sides (1X2/AH/totaler) | `propsbot/sides.py`, README-avsnittet "Fotboll sides & totals" |

## Regler
- Secrets (GitHub Actions): `NTFY_TOPIC`, `ODDS_API_KEY`; `.env` committas aldrig.
- Notiser (ntfy) bara för LIVE-spel, ett spel per spelare och match.
- Tester enligt README: `python3 -m pytest -q` (Windows: `python -m pytest -q`).
- Nya antaganden dokumenteras i README/PARAMETRAR.md, inte här - routern ska inte växa.
