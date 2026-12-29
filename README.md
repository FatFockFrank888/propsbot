# propsbot – en bot för fotboll och NBA

**En körning, två sporter.** `python -m propsbot skanna` kör fotboll (skott på mål, fouls, hörnor, sides/totals)
och NBA (poäng, returer, assist, trepoängare …) efter varandra. Ett fel i en sport stoppar aldrig den andra.
NHL togs bort 12/11 (förlorade mot Kambi: med bara Bovada+Pinnacle som referens låg sannolikheterna 6–8 pe för högt).
**NHL återinförs bara som skugga när alla fyra krav är uppfyllda:** (1) minst två oberoende skarpa spelarpropskällor, Pinnacle eller DK tvåsidigt, (2) verifierad stängning (ingen kurs äldre än 10–15 min före start), (3) modell med målvakt, PP-tid och startande målvakt, kalibrerad mot marknaden som NBA (`nba_kalibrering`), (4) minst 150 testben med t ≥ 2 mot marknaden innan notis eller tier. GitHub Actions kör den var tionde minut dygnet runt.

| Var | Vad |
|---|---|
| Webbsida | https://fatfockfrank888.github.io/propsbot/ – Spela nu · Radar · Resultat · Bokföring & analys · Parametrar, med sportväljare (Alla/Fotboll/NBA) |
| Notiser | ntfy, en kanal. Nya spel i **A och B Tier** (sedan 18/11; tidigare LIVE-spel), **ett spel per spelare och match** över alla marknader, linjer, sidor och bolag. Misslyckad notis skickas igen nästa körning. |
| Google-arket | `sheet/propsbot_ark.gs` (Apps Script) bygger Översikt (nyckeltalskort), 📊 Statistik (kurvor och uppdelningar), en flik per sport, egna flikar för 🚩 Hörnspel och 🧪 Spelarprops (bryts ut ur den vanliga fotbollsbokföringen för egen överblick) från `…/propsbot/csv/*.csv`, med A/B/C Tier som huvudrader (kör menyn *Propsbot → Bygg om arket* efter uppdatering) |
| Parametrar | [PARAMETRAR.md](PARAMETRAR.md) (`python -m propsbot parametrar`) och fliken Parametrar på webbsidan |
| Kod | `propsbot/` fotboll + NBA · `propsbot/site.py` webbsidan · `web/index.html` sidan |
| Läge | grenen `data` |

**A/B/C Tier (18/11, `propsbot/tiers.py`):** ersätter Official Bets. Varje bokfört spel hamnar i den högsta nivå
det klarar – **C** edge ≥ 4 % och statistiken talar för (bara bokföring), **B** C + CLV-fokus (Pinnacle/DK som referens,
oddset faller inte, odds 1,60–6,00; spelas), **A** B + alla parametrar (odds 1,60–3,50; spelas). Notis för nya spel i A och B.
**Sedan 29/12: 40 kr (1u) på alla spel, 1 % av kassan 4 000 kr.** Tidigare: flat 1–3u, 1u = 1 % av kassan (1u standard, 2u high, 3u maxbet). **3u är avstängt sedan 24/11** (`tier_3u_edge` = 1,0): spelen i edgebandet 12–20 % slog inte stängningen (NBA-skugga CLV −1,2 pe) och 3u gav ROI −39 % på 10 avgjorda. Slås på igen genom att sätta `tier_3u_edge` till 0,12 när fler spel visar att bandet håller. Nivåerna rättas var för sig i fliken *Tier-resultat*
så att vi ser om kraven är för strikta. Bokföring i `tiers.json`, webbens data i `site/tiers.json`. Gränserna: `tier_*` i `settings.json`.
Notisens *spela från* (23/11) räknas med edgekravet för spelets nivå (`krav_edge`: B 5 %, A dessutom källans krav,
t.ex. 6 % för props) – inte källans lägre krav – och visar *rum* (hur långt oddset kan falla), med ⚠️ snävt under 1 %.

**NBA sides & totals (18/11, `propsbot/nba_sides.py`):** moneyline, spread och totala poäng (inkl. förlängning) hos
Kambi mot Pinnacle utan marginal, med samma regler som fotbollens sides. Över på totalen stoppas vid hög
utklassningsrisk (P(|marginal| > 15) > 40 % ur Pinnacles spread). Bokföring `nba_sides_spel.json` /
`nba_sides_skugga.json`; spelen går in i A/B/C Tier som allt annat.

**Hörnmodell (18/11, `propsbot/corners.py`) – bara testdata:** football-data.co.uk (gratis CSV, hörnor per match,
17 ligor, innevarande + förra säsongen; `hornor_<säsong>.json` i läget, hämtas högst var 12:e timme). Väntade hörnor =
marknadens förväntan ur Pinnacles 1X2 och mål 2,5 × lagens egna hörnor utöver oddsen, negativ binomial per lag.
Jämförs mot Unibets hörnor totalt, lagens hörnor och hörnhandikapp; ett testspel per match i
`bokforing_hornor_test.json` (typ *Hörn-test*), med Kambis pris utan marginal sparat för att mäta modellen mot marknaden.
Inga notiser och inte i A/B/C förrän modellen visat sig.

**Mina spel & livebevakning (18/11, `propsbot/mina.py`, `propsbot/livewatch.py`, `.github/workflows/live.yml`):**
tryck **＋ Jag tog spelet** på ett spel (odds, units och bolag förifyllda, ändra till det du fick). Klicket skickas till
ntfy-kanalen `<NTFY_TOPIC>-mina` (ingen telefon prenumererar på den); boten läser den vid varje körning och sparar
`mina_spel.json` (rättning, resultat och CLV på **ditt** odds). Fliken *Mina spel* visar livescore direkt från ESPN.
När ett av dina spel startar inom 25 min startar `bevaka-odds` arbetsflödet `live-bevakning`, som läser ESPN var 20:e
sekund och skickar en notis för varje händelse som rör ditt spel (retur, poäng, trepoängare, assist, skott, mål, straff,
rött kort, hörna, bortdömt mål) tills spelet är vunnet/förlorat eller matchen slut. Fulla notiser även nattetid.

**Över eller under:** båda sidor prövas på samma krav; den sida som har EV+ och klarar alla regler spelas.
Under kräver en tvåsidig eller skarp referens. Fotbollens Kambi-marknader (skott på mål) är bara
"över/ja", så där finns ingen undersida att spela.

**Secrets** (Settings → Secrets → Actions): `NTFY_TOPIC`, `ODDS_API_KEY`. Valfria: `PROPLINE_API_KEY`, `ODDS_PAPI_KEY` (bet365-spelarprops via OddsPapi, bulk, 250 anrop/månad, bara datainsamling till vidare). Pinnacle använder den publika gästnyckeln i koden.

---

## Fotbollsdelen

Skott, skott på mål, mål och assist per spelare. Sannolikheterna gäller **givet
att spelaren spelar** (annars stryks spelet).

## Kedjan

```
startelva/minuter ─┐
Pinnacle 1X2+total ─┼─> lagvolym per skottyp (volymfaktor + matchup) ─> matchsimulator
motståndarprofil ──┘                                                     (10 000 matcher)
                                                                               │
Pinnacle props (tvåsidigt) ─┐                                          modellens p
Kambi-bolagen (en röst) ────┴─> marknadens p ──> blandning i log-odds ──> nivåkalibrering
                                                                               │
                                     bästa spelbara odds ──> edge / spela från / insats / tak
```

| Fil | Innehåll |
|---|---|
| `propsbot/config.py` | **Alla parametrar** (halveringstider, krympning, vikter, k = 200, edge, oddsgränser, insatser) |
| `propsbot/form.py` | Dagsform: viktade snitt i spelade minuter, krympning mot positionsprior, rollbyte, lag- och motståndarprofiler |
| `propsbot/volume.py` | Pinnacles väntade mål → lagets skott per typ. Matchup (lågt block → distans/nick, hög backlinje → kontring), domare, väder, tak ±18 % |
| `propsbot/simulator.py` | Minut-för-minut-simulering: byten, rött kort, ställningseffekter, straffordning, assist, målvakt. Kalibreras mot Pinnacles mål |
| `propsbot/market.py` | Marginalborttagning (power/Shin), Pinnacle → λ, Unibets ensidiga marginal m(odds), skattning av m mot Pinnacle, konsensus |
| `propsbot/kambi.py` | Hittar bolag med samma leverantör, Kambis huvudpris (median), eftersläpning per bolag, eftersläpande priser |
| `propsbot/blend.py` | Modellvikt (startelva, Pinnacle, oenighet, marknad), nivåkalibrering, klustrat standardfel per match |
| `propsbot/decision.py` | Edge ≥ 2 % (4 % mål/assist), odds 1,40–6,00, spela från, ¼ Kelly, ett ben per spelare och familj, tak per match, stoppregler |
| `propsbot/quant/` | Kvantlager i skuggläge (docs/PLAN.md): power-devig med k, walk-forward per match med embargo och läckagekontroll, dataset ur bokföringarna, marknadsankrad residual (logit-offset), Platt/isotonisk kalibrering, NB-form ur residualer, ¼ Kelly med korrelationstak, mått och befordringsregel. `python tools/quant_report.py --ledger nba_modelltest.json --tiers tiers.json --kalib nba_kalibrering.json.gz --benlogg benlogg_avgjorda.json` (även viktanalys för NBA-modellen och fotbollens benlogg mot marknaden) |
| `tools/backtest_per90.py` | Backtest av fotbollens spelarmodell: per framträdande (i dag) mot per 90 med Empirical Bayes och positionsprior (`propsbot/quant/fb_rates.py`, `fb_minutes.py`). Resultat: `docs/archive/BACKTEST_PER90_2026-11-26.md` |
| `tools/gbm_experiment.py` | Offlineexperiment: LightGBM-residual (marknaden som init_score) mot linjär residual på NBA:s kalibreringslogg. Kräver `pip install lightgbm`, som inte ingår i botens krav |
| `propsbot/store.py` | SQLite-logg: beräkningar, stängning, utfall → CLV och kalibrering |
| `propsbot/sources/` | Inläsning. `json_source.py` läser formatet i `examples/match.json` |

## Snabbstart på Windows

1. Packa upp zip-filen (högerklicka → Extrahera alla).
2. Dubbelklicka på **start.bat**. Den installerar det som behövs och börjar bevaka oddsen.
3. Installera appen **ntfy** på mobilen och prenumerera på kanalnamnet som visas överst i fönstret.
   Varje nytt spelbart ben ger en notis som plingar.

Källor (gratis, inga krediter): Kambis öppna flöde (Unibet, Paf, ATG, LeoVegas, Svenska Spel …)
och Pinnacles gästflöde som skarp referens. The Odds API är avstängt som standard
(`use_the_odds_api`). William Hill, onexbet och Pinnacle används bara som jämförelse,
aldrig som spelbolag (`excluded_books`).

Om något inte fungerar: innehållet i `diagnos\diagnos.txt` visar vilken källa som felar,
och råsvar sparas i `diagnos\` så att tolkningen kan rättas.

### Inställningar (`settings.json`)

| Nyckel | Betydelse |
|---|---|
| `sports` | Ligor (The Odds API-nycklar, t.ex. `soccer_epl`) |
| `hours_ahead` | Hur långt fram matcher hämtas |
| `prop_markets` | `player_shots_on_target`, `player_shots`, `player_goal_scorer_anytime`, `player_assists` |
| `regions` / `bookmakers` | Region (`eu`, `uk`) eller en lista med bolag (max 10 = en region i kostnad) |
| `playable_books` | Bolag ni kan spela hos. Tom = alla utom Pinnacle |
| `kambi_hint_prefixes` | Bolagsnamn som räknas som samma Kambi-grupp (gruppering sker även automatiskt) |
| `max_events_per_run` | Tak för antal matcher per körning (skyddar krediterna) |
| `bankroll` | Bankrulle i kronor, för insatskolumnen |

**Krediter:** varje match kostar (antal marknader × antal regioner). Fyra prop-marknader i en region = 4 krediter per match. Svar cachas i 4 minuter.

**Läge just nu:** utan spelardata jämförs bästa pris mot en marknadskonsensus från de *andra* bolagsgrupperna (Pinnacle väger tyngst, Kambi räknas som en röst). Utan Pinnacle eller tvåsidigt pris i konsensus höjs edgekravet med 3 procentenheter. När spelardata kopplas in tar simulatorn över.

## Kör (utvecklare)

```bash
pip install -r requirements.txt
python3 examples/make_example.py       # påhittad exempelmatch
python3 -m propsbot demo examples/match.json
python3 -m propsbot skanna          # kräver ODDS_API_KEY
python3 -m propsbot bolag
python3 -m pytest -q
```

## Det som saknas (kräver era konton/nycklar)

1. **The Odds API-kopplingen** (`sources/the_odds_api.py`) är skriven och testad mot API:ets dokumenterade format, men ännu inte mot riktiga anrop.
2. **Händelsedata-adapter** (skott med position/typ, xG, xA, minuter, startelvor) → `PlayerMatchRow`/`TeamMatchRow`.
3. **Avräkningsdefinitioner**: träna på samma källa som bolaget avräknar efter (blockerade skott, assist).
4. **Walk-forward-backtest** för att trimma parametrarna i `config.py` på log loss och CLV.

## Fotboll sides & totals (från 5/11)

`propsbot/sides.py` jämför Kambis 1X2, mål över/under och asiatiskt handikapp (halvlinjer) med Pinnacle utan marginal. Det körs i samma skanning som fotbollens props.
- Spel som klarar reglerna bokförs i `sides_spel.json`, och stoppade spel med minst 1 % edge i `sides_skugga.json`.
- Spelen rättas mot ESPN:s slutresultat.
- Reglerna: edge 3–10 %, odds 1,60–4,00, Pinnacles insatsgräns minst 1000, oddsfall/sharp money som övriga sporter och ett spel per match.
- Datainsamling tills ca 50 spel visar att vi slår Pinnacles stängning (`pin_stang_p`). Då sätts `sides_live: true` och notiserna slås på.
- **Asiatiska linjer:** hela linjer och kvartslinjer finns med (push = insatsen tillbaka, kvartslinje = halv vinst/förlust).
- **Startelvor (`propsbot/lineups.py`):** både sides och fotbollsprops blir spelbara först när ESPN visar båda startelvorna, eller inom 55 min före avspark. För props måste spelaren dessutom starta. Tidigare edges bokförs som skugga.

## Odds Alert (oddsvakt, från 23/11)

Oddset hinner ofta falla innan du öppnar bolaget (17 % av A/B-notiserna ligger under lägsta oddset redan vid nästa skanning, 41 % inom en timme), och var femte kommer tillbaka senare – ofta bara i några minuter. `propsbot/oddsvakt.py` (`python -m propsbot oddsvakt`, arbetsflödet `oddsvakt.yml`) läser därför Kambi-oddset var 30:e sekund för alla A/B-spel som fått notis, fram till start:

- **ODDS ALERT ✅** – oddset är tillbaka på/över lägsta oddset: ta det nu (hög prioritet).
- **ODDS ALERT ❌** – oddset har fallit under lägsta oddset, eller spelet är borta hos bolaget: spela inte.
- Lägsta odds = max(spela från, oddset som ger edgekravet mot den senaste skarpa sannolikheten från skanningen).
- Två läsningar i rad krävs för ett nytt läge och högst en notis per spel och 10 min. Spel du tagit ("Jag tog spelet") bevakas inte.
- Egna bevakningar från webbsidan (eget lägsta odds) skickas till samma ntfy-kanal som "Jag tog spelet" och bevakas likadant.
- Startas av bevaka-odds när det finns något att bevaka; sparar sina egna filer (`oddsvakt_lage.json`, prisloggen `oddsvakt_logg.jsonl`, `site/oddsvakt.json`) i datagrenen var tionde minut.

**Egen Telegram-chatt "Odds Alert":**
1. Skapa en grupp (eller kanal) i Telegram som heter **Odds Alert**.
2. Lägg till samma bot som för de andra chattarna (för en kanal: som administratör).
3. Skriv något i gruppen och öppna `https://api.telegram.org/bot<TOKEN>/getUpdates` – chat-id står under `"chat": {"id": -100…}` (gruppers id är negativa).
4. Lägg in id:t i `settings.json` under `telegram_chats.oddsvakt` (i stället för `null`) och pusha.

Saknas `telegram_chats.oddsvakt` går Odds Alert till nivåchatten (A/B-notiserna) – rubrikerna börjar ändå med ODDS ALERT. Inställningar: `oddsvakt_on`, `oddsvakt_poll_s` (30), `oddsvakt_cooldown_s` (600), `oddsvakt_bekrafta` (2).


## NBA: utvärdering och modellversion (2026-11-11)

Se `GRANSKNING_NBA.md`. Efter varje NBA-skanning skriver `propsbot/nba_eval.py` `nba_utvardering.json/.md`
(Brier/log loss modell vs marknad på samma spel, CLV med block-bootstrap, ROI flat och med modellens insats,
drawdown) och en status per marknad (insufficient_data / shadow / validated / degraded). Degraded ger inga
LIVE-spel. Nya prognoser märks med `modellversion` och `prognos_ts`; äldre rader ändras aldrig.
Kör lokalt: `python -m propsbot.nba_eval <mapp>`.

## NBA: kalibrering av modellen (2026-11-20)

`propsbot/nba_kalibrering.py` loggar **alla** ben modellen räknar på (inte bara de som bokas) i
`nba_kalibrering.json.gz`, rättar dem mot ESPN och skattar om kalibreringen per marknad efter varje skanning:
marknaden (M0), kalibrerad marknad (M1) eller marknad + modellens avvikelser (M2), prövat framåt på de nyaste
benen. Modellen får vikt (M2) bara om den slår marknaden spel för spel (t ≥ 2). Modelltestet bokar bara på
marknader med M2, med den kalibrerade sannolikheten. Status: `nba_kalibrering_modell.json` och loggraden
"NBA kalibrering" i diagnosen. Bakgrund: `docs/archive/ANALYS_2026-11-20.md`.
