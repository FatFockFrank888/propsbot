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

## Arbetsregler (ändra inte utan att fråga)

## Token- och kontextdisciplin
- Läs aldrig hela stora filer (`web/index.html` 146 kB, `propsbot/nba.py`, CSV/JSON). Grep först, läs sedan bara intervall (offset/limit).
- Delegera bred sökning/kartläggning till `scout` (Haiku, read-only). Be om <400 ord med fil:rad. Starta inte agenter för sådant du kan göra med en grep.
- Analysera CSV med små skript som skriver ut sammanfattningar, aldrig råa rader.
- Ingen omläsning av filer du just redigerat. Kör bara relevanta tester (`pytest tests/test_x.py -q`), hela sviten en gång före commit.

## Arbetsgång
1. Regel 2: före större ändringar, presentera Mål, Kritisk diagnos, Valt upplägg + förkastade alternativ, Risker, Byggplan och vänta på godkännande.
2. Var kritisk och oberoende. Försvara inte trösklar som data motsäger. Ändra inte trösklar på ROI ensamt (brus), använd CLV + ROI och minst ~150 avgjorda.
3. Inga falska notiser, inga skrivningar till skarpt Sheet/data-gren från tester. Telegram testas bara torrt.
4. `settings.json` är enda sanningen för parametrar. Uppdatera PARAMETRAR.md/README när värden ändras.
5. Commit/push direkt till `main` (28/11: inget gren+PR-steg längre – ändringar ska gå live direkt, användaren vill inte klicka merge varje gång).

## Arbetssätt för större uppgifter (fr.o.m. 29/11)
1. **Underagenter**: för bred research, oberoende delproblem eller flera perspektiv samtidigt - kör flera Claude-sessioner/subagents parallellt ("Launch X sub-agents to handle this") istället för att göra allt sekventiellt själv.
2. **Skriv en implementation spec innan större bygge**: en detaljerad plan (mål, avgränsning, beslut) innan kod skrivs, så fel antaganden fångas tidigt istället för i efterhand.
3. **Intervjua mig**: för oklara/komplexa uppgifter - ställ frågor för att få fram kraven innan specen skrivs, sammanfatta tillbaka som en spec för godkännande (samma princip som Regel 2 ovan, men med frågor istället för att gissa).
4. **Verifiera innan bygge (tre lager)**: uppdaterad CLAUDE.md/dokumentation, rätt verktyg påslagna, och tydliga punkter där en människa måste validera innan något går vidare (särskilt skarpa ändringar, se Regel 1-3 ovan).
5. **Bygg en skill utifrån en konversation**: när ett arbetssätt upprepas, destillera det till en återanvändbar skill (med en "gotchas"-sektion) istället för att återupprepa samma instruktioner varje gång.
6. **Automatisera med stor försiktighet**: bara uppgifter som inte kräver "smak"/omdöme och där 80 %-bra resultat är acceptabelt. Annars: AI som stöd i processen, inte full automation.

## Fakta om repot
- Fotboll + NBA. NHL borttagen 12/11 (för hög p mot Kambi). Notiser: Telegram + ntfy (`propsbot/notify.py`).
- Tier-enhet: 1u = 1 % av kassan. Gamla källböcker (Live/Spel/Skugga) använde 0,2 %.
- Webb och CSV publiceras från grenen `data` (site/csv/*.csv); Sheet läser dem via IMPORTDATA (`sheet/propsbot_ark.gs`).
