---
name: plan-project
description: Planera ett nytt projekt eller ta in ett befintligt projekt i stack-systemet (g/p/m/a). Intervjuar användaren med flervalsfrågor (inga prompter behöver skrivas), skriver en spec, väljer lämpliga stackar med motivering och genererar agentprompter. Använd när användaren säger "planera projekt", "vilken stack", "audit av projekt", "ta in projektet", eller startar något nytt som saknar spec.
---

# plan-project

Mål: användaren ska bara svara på frågor. Skillen gör svaren till spec, stack-val och färdiga agentprompter.

## Två lägen
- **new** – nytt projekt. Intervju → spec → stack-val → prompter → godkännande → installation.
- **audit** – befintligt projekt. **Endast läsning.** Skriv aldrig något i läget. Resultat: kort rapport (se Steg 1 + 4), ändringar först efter uttryckligt "kör" för just det projektet.

## Steg
1. **Läs (billigt).** `CLAUDE.md`, `.claude/`, filstruktur, `settings.json`, README. Grep först, läs intervall, aldrig hela stora filer. Notera projektets egna regler (t.ex. push-regler, fasgodkännande, skuggläge) – de gäller alltid före stackens.
2. **Intervju.** Använd AskUserQuestion, högst 4 frågor per runda, flerval med "Vet inte" som alternativ. Frågor, i ordning, hoppa över det som steg 1 redan besvarat:
   1. Typ: live-kod med pengar/notiser · dataanalys/statistik · litet verktyg/skript · dokument/guider · desktop-/spelverktyg.
   2. Var körs det: schemalagt/Actions · lokalt på användarens dator · manuell deploy.
   3. Vad är uppgiften nu: nytt bygge · felsökning · underhåll/test · research.
   4. Vad får inte gå sönder (data, pengar, Sheet, notiser) och hur mycket vill användaren granska själv.
   "Vet inte" → försiktigt standardval, skrivs som antagande i specen.
3. **Spec.** Skriv `SPEC.md` (eller visa i chatten om projektet inte ska få filen): Mål · Avgränsning · Beslut · Antaganden · Risker · Byggplan · Människa-kontrollpunkter (var användaren måste godkänna). Max en sida.
4. **Stack-val.** Läs `references/stack-rubric.md`. Föreslå 1–2 stackar, **högst en primär per roll** (review, planering, utredning), och skriv uttryckligen vilka överlapp som väljs bort. Motivera i en rad per stack. Märk allt som inte är verifierat som *preliminärt*.
5. **Agentprompter.** Generera uppgiftsprompter ur specen: mål · berörda filer · "klart när" · vad som inte får röras · vilken stack-skill som ska användas. Användaren ska aldrig behöva formulera dem.
6. **Stopp för godkännande.** Visa spec + stack-val + prompter. Skriv ingenting förrän användaren sagt ja för just det här projektet.
7. **Installation (efter ja).** Gör bara två saker och rör aldrig befintliga regler:
   - `.claude/settings.json`: lägg till `extraKnownMarketplaces` och `enabledPlugins` (slå ihop med befintligt, skriv inte över). Format: `"extraKnownMarketplaces": {"<marketplace-name>": {"source": {"source": "github", "repo": "owner/repo"}}}` och `"enabledPlugins": {"<plugin>@<marketplace-name>": true}`. Nyckeln måste vara marketplacens eget `name` i dess `marketplace.json`. Inställningarna gäller först efter att mappen godkänts som betrodd.
   - `CLAUDE.md`: lägg till en routing-rad (mall nedan). Ta aldrig bort eller skriv om befintliga regler.

## Routing-mall (läggs i projektets CLAUDE.md)
```
## Stackar (plan-project, <datum>)
| Roll | Stack/skill | När |
|---|---|---|
| Review | <t.ex. gstack /review> | före commit av kod som rör <pengar/data> |
| Utredning/bevis | <t.ex. pstack prove-it-works> | innan en tröskel/slutsats ändras |
Avstängt: <t.ex. ship/PR-skills> (projektets egen push-regel gäller).
```

## Hårda regler
- Audit-läget skriver aldrig. Installation kräver ja per projekt.
- Aktivera aldrig ship/PR/merge-skills eller obevakad autonomi i projekt med pengar eller notiser.
- Aktivera bara skills projektet behöver (kontextkostnad). Aldrig "alla".
- Respektera projektets egna arbetsregler (t.ex. propsbot: push direkt till main; bettmoto: godkännande per fas, skuggläge först, inget Anthropic API i drift).
- Inga hemligheter, nycklar eller personuppgifter i spec, prompter eller routing-rader.
- Notiser/Telegram testas bara torrt. Inga skrivningar till skarpt Sheet eller data-gren.
- Ändra aldrig trösklar på ROI ensamt; kräv CLV + ROI och ca 150 avgjorda.

## Gotchas
Se `references/gotchas.md`. Lägg till en rad där varje gång ett stack-val visade sig fel.
