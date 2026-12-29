# Merge-plan: propsbot + BettMoto → en maskin (utkast 2026-12-14, ej godkänd)

## 1. Vad datan säger

### Propsbot (data-grenen, site/csv, 9 356 avgjorda rader)
| Mått | Värde |
|---|---|
| CLV snitt (alla) | **+3,8 %**, 61 % av spelen slår stängning |
| ROI (alla, inkl. skugga/test) | +2,0 %, 95 % KI −0,4 % till +4,3 % |
| Live (Typ=Live) | n=191, +5,6u, ROI +4,1 % (KI −13 % till +22 %) |
| NBA Spel | n=745, +53,6u, ROI +5,4 %, CLV +4,8 % |

**Slutsats:** "vinnande" bärs av CLV (stabilt positivt över ~9 400 spel), inte av ROI – ROI är ännu inte signifikant skild från 0. Det räcker för att välja propsbot som bas, men inte för att släppa *allt* live.

**Vinnare (behåll/prioritera):** Fotboll 1X2 (n=2030, +4,0 %, CLV +4,7 %), Mål totalt (n=814, +11 %), Sides (+21,5 %), NBA Poäng, Assist, Trepoängare (+10,9 %), B Tier båda sporterna.
**Förlorare (stäng/skugga):** Fouls-test (−16,8 %), Skott på mål (−33 %), Hörnor (−25 %), NBA PRA (−24,7 %), NBA spread (−40 %), NBA Returer (−5,5 %), **A Tier i båda sporterna** (NBA −19,8 %).
**Röd flagga:** NBA Steals +30 % ROI men bara 35 % slår stängning → tur, inte edge.

### Alternativa mållinjer
| Grupp | n | ROI | CLV |
|---|---|---|---|
| Standard 2.5 | 315 | +21,7 % | +3,4 % |
| Alt Över (3.0/3.5/4.5) | 234 | +14,7 % | +6,0 % |
| Alt Under (1.5/3.0/3.5) | 265 | −6,5 % | +4,2 % |
| 1.5 Ö/U | 9+9 | för litet | – |

Alt-linjer är inte värdelösa i sig (Ö-sidan har högst CLV), men alt-Under förlorar. Din regel – *alt-linje bara om standardlinjen har värde åt samma håll* – är rimlig och lätt att bygga.

### BettMoto
- Resultat ur BettMotos fyra Sheets (Översikt = tagna spel, Modell-översikt = alla rekommenderade), läst 2026-12-14:

| Sheet | Tagna (n, ROI) | Rekommenderade (n, ROI) | Props |
|---|---|---|---|
| NBA | 3, +196 % | 9, +30,4 % | 0 |
| NHL | – | 18, +41,4 % | 0 |
| Fotboll (konsensus) | 12, −2,3 % | 278, +0,7 % (sedan 4/12) | – |
| Tennis | 0 | 0 | – |

Inga CLV-kolumner i Sheets. **Slutsats:** inget i BettMoto har bevisad edge – urvalen är för små (NBA 9, NHL 18) eller nära noll (fotboll +0,7 % på 278). Propsbots fotboll 1X2 (n=2030, CLV +4,7 %) gör samma jobb bättre. Det bekräftar upplägget: BettMoto bidrar med ramverk, inte modeller.
- Skuggspel på BettMoto-sajten (fatfockfrank888.github.io/bettmoto, läst 2026-12-14) – modellerna har **negativ CLV**:

| Sport | Avgjorda skuggor | ROI | CLV | Slog stängning |
|---|---|---|---|---|
| NBA sidor/totaler | 54 | −23,3 % | −4,5 % | 22 % (18) |
| NBA-props | 74 | −15,2 % | −6,8 % | 2 % (66) |
| NHL | 155 | −14,5 % | −2,3 % | 26 % (73) |
| Tennis | 1 | – | −3,1 % | 0 % (1) |

  Spärrarna fungerar: "Låg edge" (−42 %) och "Matchspärr" (−25 %) i NBA skyddar pengar. Modellerna kalibrerar för högt (väntad träff 47–58 %, faktisk 37–45 %). Tennis följer ändå med i skugga enligt beslut; den får visa CLV under säsongen.
- **UI att ta med till nya sajten:** sportväljare, flik "Skuggspel" med utvärdering *per spärr/skäl*, kalibreringstabell (väntad mot faktisk träff), "Mina öppna spel", livescore.
- Ark som pensioneras i fas H (efter godkännande): BettMoto – NBA `1YuQwUC-…`, NHL `1E63gzQ_…`, Fotboll `1QnTGUKt…`, Tennis `1Broiw-t…`.
- Live i dag: bara NBA moneyline/spreads. Tennis, NHL, NBA-totaler, props, fotboll = skugga (stoppade för att de inte slog marknaden).
- Styrkan är **ramverket**, inte modellerna.

## 2. Vad vi tar från vardera

| Från propsbot (bas) | Från BettMoto (portas in) |
|---|---|
| Hela skanningen (Kambi vs Pinnacle, devig, NBA-/fotbollsmodeller) | Noll-hallucination: saknad data → inget spel |
| Tier-system, CSV-export, webb-PWA, Sheet via IMPORTDATA | Outlier-källa = datafel (källkontroll) |
| Live-/oddsvakt, ntfy | **Bevisregel per marknad** (CLV-grind innan live) |
| ~60 testfiler | Kelly 0,20 + insatstak + avrundningsregel |
| | Telegram polling + "Ta spelet"-knapp → bokföring |
| | Hälsolarm (max 1/6 h), dagssammanfattning, resultatbesked |
| | Två bokföringar: tagna spel vs alla förslag |

**Tennis följer med** (beslut 2026-12-14): den är inte motbevisad, bara obevisad pga uppehåll. Portas in som skuggmodul och går live automatiskt när den klarar bevisregeln (CLV) under säsongen.

Arkiveras: NHL, NBA-totaler, fotbollsmodell (alla i skugga utan bevis).

**Förlorare som tas bort ur propsbot** (beslut 2026-12-14): NBA Returer, NBA spread, NBA PRA, fotboll Skott på mål, Hörnor, Fouls, A Tier-logiken ses över. Fotbollens Sides (+21,5 %) behålls – det är NBA-spreaden (−40 %) som förlorar.

## 3. Valt upplägg
**Propsbot-repot blir maskinen.** BettMoto-delar portas in som moduler (`propsbot/guard.py`, `propsbot/gate.py`, `propsbot/telegram_bot.py`, `propsbot/health.py`). BettMoto-repot arkiveras (read-only) när allt är verifierat.

Förkastade alternativ:
- *BettMoto som bas* – dess live-del är smal och resultat saknas; propsbot har bevisad CLV.
- *Nytt tomt repo* – flyttar fungerande kod i onödan, bryter Sheet/webb-länkar och historik.
- *Köra båda parallellt med gemensam notis* – löser inte "en maskin", dubbel drift.

## 4. Risker
- Port av Telegram-polling kan ge dubbla notiser medan båda botarna kör → BettMoto-workflows pausas samma dag som propsbot tar över.
- Bevisregeln stänger marknader som i dag spelas → färre spel. Det är avsikten.
- Sheet-byte bryter användarens befintliga vyer → nya Sheet byggs bredvid, gamla raderas först efter godkännande.
- ~~Dubbletter och felräknade vinster~~ Utrett 2026-12-14, inga verkliga fel: "dubbletterna" var olika spelare i samma match; 35 av 40 "fel" vinster är insatsen avrundad till en decimal i CSV:n (resultatet räknas på exakt insats), 2 är AH-kvartslinjer (halv vinst), 5 är tier-spel där resultatet tas från källspelets odds (±0,05). sammanfattning.csv är korrekt UTF-8; "TrÃ¤ff" uppstår bara om filen läses som Latin-1.

## 5. Byggplan (dina steg 4–10)
| Fas | Innehåll | Kontroll innan nästa |
|---|---|---|
| A | Datastädning: dedup, rätta 41 vinster, hämta BettMoto-ledger | Siffror stämmer mot Sheet |
| B | Alt-linjeregel + stäng förlorarmarknader (in i skugga) | Tester, torrkörning |
| C | Porta guard + bevisgrind + Kelly-tak | Tester, torrkörning |
| D | Telegram-bot (polling, Ta spelet, sammanfattning, hälsolarm) → pausa BettMoto | Testnotis till dig, inga dubletter |
| E | Design: 3 förslag (webb + Telegram-format + Sheet) | Du väljer |
| F | Ny Sheet + ny webb enligt valt förslag | Du godkänner |
| G | Live: alla marknader som klarar bevisregeln | Ditt ja |
| H | Städning: BettMoto arkiveras, döda moduler, gamla grenar, gamla Sheets | Lista godkänns före radering |
| I | Utvärdering efter ~2 veckor live | – |

## 6. Förbättringsförslag
1. Dela på bokföringen: ROI/CLV ska rapporteras **per spelad typ**, aldrig blandat med skugga/test (dagens totalsiffra blandar).
2. Stäng A Tier eller vänd logiken – högsta tier förlorar i båda sporterna, tyder på överskattad edge (sänk `max_plausible_edge` eller kalibrera).
3. CLV-grind istället för ROI-grind för live (redan projektregel – automatisera den).
4. Avveckla överlappande `live.py`/`livewatch.py`/`oddsvakt.py` till en modul.
5. Telegram-chattid hårdkodat i BettMotos publika Code.gs – flytta till Script Properties.

## 7. Status (2026-12-14)
- Fas A klar: inga verkliga datafel i propsbots bokföring.
- Fas B klar (5fc2041f1): alt-linjeregel, förlorarmarknader stängda.
- Fas C klar (89af2c12a): matchspärr, källor oense, avvikande pris, sparrar.csv. Edgegolv fotbollssides 3 % -> 2 % (ccc932848).
- Fas D klar (ec3d4c3da): Telegram Ta spelet, dagssammanfattning, hälsolarm, inga GONE-pushar.
- BettMotos sex GitHub-workflows avstängda (disable, ej borttagna) 2026-12-14. Återstart: `gh workflow enable <id>` i bettmoto-repot.
  Apps Script-tickarna i BettMotos ark triggar fortfarande repository_dispatch men startar inget; stängs i fas H.
- Fas E: designriktning vald 2026-12-15 = **E · Kupongen mörk** (canvas https://claude.ai/artifact/A47d1wVrXYtBbsfo2Lh5nV): djup marin #111A2B, kort #1B2539, orange knappar #FF6A2B, mätare "spela från" grön #3FCB94 och gul #E8A93A, Big Shoulders Display (odds) + Spline Sans. Telegram följer appens tema i Telegram (boten kan inte färga notiser).
- Telegram-notis: format 2 "med spela från" vald 15/12 (telegram_format).
- Fas F: webben i tema E och mörkt Sheet-skript med flik Spärrar (e38665047). Nytt Sheet "Propsbot" skapat 2026-12-15: https://docs.google.com/spreadsheets/d/1sYFE78y8Qqh2GGxg9adoROorezy7NYbvENSxIkoqSVg (skriptet installeras en gång för hand).
- Fas G (2026-12-15): ingen ändring – alla spelade marknader har positiv CLV, ingen har nog spel för säker ROI. A Tier behålls (högst CLV, +2,5 pe NBA). Avstängda marknader blir högst C i nivåerna (0424e5ee4). Att följa: steals slog stängningen i 100 % (misstänkt död DK-referens).
- Fas H (2026-12-15): BettMoto-repot arkiverat på GitHub (gh repo unarchive ångrar), de fyra BettMoto-arken omdöpta "ARKIV – …", 15 gamla grenar sparade som taggar arkiv/* och raderade (data-arkiven shadow-data och archive/clv-era-data kvar), top5.py och alt_elasticitet.py borttagna, gamla rapporter flyttade till docs/archive/. Tidsutlösarna i BettMotos Apps Script (tickDaily, tick5, tick30) borttagna 2026-12-15. Kvar för dig: döp om gamla "Propsbot"-arket (1/11). Avstängd men kvar i koden (går att slå på i settings): corners, fouls, spelarprops, parlays.
- Tennis (2026-12-15): skuggmodul propsbot/tennis.py – Kambi matchvinnare mot Pinnacle utan marginal, ATP/WTA singel, rättning via ESPN, CLV mot Pinnacles stängning. Ingen notis, ingen insats, inte i A/B/C Tier. BettMotos modell flyttades inte (förlorade mot stängningen). Live först efter bevisregeln och ett beslut av användaren. Nytt ark: "Propsbot v2.0".
- Fas I, första avstämning (2026-12-15, data-grenen 00:20 UTC). Full utvärdering flyttad till 2027-01-29 (användarens beslut 15/12).
  - Nivåer, avgjorda (units-viktad ROI, CLV mot skarp stängning): NBA A n87 −19,8 % CLV +2,50 · NBA B n697 +2,7 % CLV +2,07 · NBA C n637 +1,7 % · Fotboll A n65 −0,2 % CLV +2,07 · Fotboll B n51 +61,3 % · Fotboll C n306 +0,1 %.
  - Mina spel: 126 avgjorda 18–28/11, +13,3u, ROI +9,3 %, CLV +1,52 pe, 71 % slog stängningen. Inga tagna efter 28/11 (spelnotiser var avstängda 28/11–14/12).
  - Sedan fas B: 2 A/B-spel på avstängda marknader (pra 22:37, returer 23:43 UTC 14/12), båda före spärren 0424e5ee4 (23:49 UTC). Inga efter.
  - Steals och blocks: CLV går inte att mäta. Skarpa referensen rör sig inte (median 0 pe, i hälften av spelen exakt lika bokförd sannolikhet; Pinnacle 0 och DK 1–4 av 27–53 spel). "100 % slog stängningen" är alltså edgen vid bokning, inte bevis. Poäng/trepoängare rör sig normalt (−1,1 pe median).
  - Pinnacle-avbrott: HTTP 503 14/12 12–16 UTC (26 skanningar), fotbollens sides hittade 0 matcher hela söndagseftermiddagen. Inget larm, eftersom inget kraschade. Enda avbrottet i december.
  - Tennis: 0 matcher (uppehåll), steget kör utan fel.
- Avbrottslarm för Pinnacle byggt 2026-12-15 (4c60dff99).
- Beslut 2026-12-15: steals och blocks **behålls i B** men bevakas. CLV kan inte användas som bevis för dem (referensen rör sig inte), så de bedöms på ROI och antal avgjorda. Vid utvärderingen 29/1 2027: räkna ROI med medelfel för steals och blocks var för sig; sänks till C om ROI vänder negativt eller medelfelet visar att plus inte kan skiljas från noll när ~150 avgjorda nåtts.
- Kvar: full utvärdering 2027-01-29, schemalagd uppgift "propsbot-utvardering-januari" (inkl. steals/blocks enligt ovan, Ta spelet-knappen i bruk, tennisläget efter säsongsstart).
- **29/12: bokföringen före 15/12 skrevs över** 2026-12-15 00:36 UTC (hämtningen av datagrenen hängde, körningen började om från tomt). Rättat i bevaka.yml (dd4a2da54). Historiken läggs tillbaka av tools/aterstall_1512.py (markör: aterstalld_1512.txt i datagrenen). Units före 29/12 är 1–3u à 10 kr, efter 1u à 40 kr: jämför perioderna med platt ROI, inte units-viktad.
- **29/12: topp-urval** märks i bakgrunden (`topp` i tiers.json, `tier_topp` i settings.json). Vid utvärderingen 29/1: jämför platt ROI och CLV för märkta spel mot övriga A/B, per sport, bara spel bokade efter 29/12. Användaren vill spela 2–8 spel per dag (topp 5 NBA, topp 2 fotboll) om urvalet håller.
