# Propsbot – arbetsregler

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

## Stackar (plan-project, 2026-12-12)
| Roll | Skill | När |
|---|---|---|
| Review | `/code-review` (inbyggd) | före commit av kod i `propsbot/` som rör odds, notiser, LIVE-spärr eller insats. gstack `/review` först efter manuell installation på datorn (`./setup`, kräver Bun) |
| Bevis | `/principle-prove-it-works` (pstack) | innan något deklareras klart |
| Siffror | `/principle-explain-the-number` (pstack) | före en tröskel eller slutsats ändras; kräv CLV + ROI och ca 150 avgjorda |
| Felsökning | `/principle-fix-root-causes` (pstack) | vid buggar: reproducera, hitta första felsteget, fixa där |

pstack-skillsen har `disable-model-invocation`: de körs bara när de anropas med `/` eller nämns i en prompt.
Planering: Regel 2 ovan (ingen stack). Avstängt: ship/PR/merge-skills och obevakad autonomi; push direkt till `main` (arbetsregel 5) gäller. Licens: `.claude/skills/PSTACK-LICENSE.md`.
