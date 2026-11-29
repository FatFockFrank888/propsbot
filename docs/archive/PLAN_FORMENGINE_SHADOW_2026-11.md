# Plan: Nytt spelanalyssystem & spelmotor från scratch ("Formmotorn") - ARKIVERAD

> **Skrotad och arkiverad 2026-11-29 på användarens begäran.** `formengine/`
> togs bort från den aktiva koden samma dag - full historik finns i git
> (sista commit med `formengine/` intakt: `05f85ca4b`), och den faktiska
> insamlade skuggdatan (NBA/fotboll/hockey) finns kvar, orörd, på den
> separata `shadow-data`-grenen. Google Sheet och Claude Artifact-dashboarden
> för shadow-systemet märktes också arkiverade samma dag. Planen nedan är
> historisk - inget av detta styr längre repots aktiva utveckling.

> Ersätter den gamla CLV/edge-baserade planen, se `docs/archive/PLAN_CLV_ERA.md` och
> `docs/archive/PLAN_FOOTBALL_PROPS_CLV_ERA.md` för historik. Denna plan är godkänd
> av användaren 2026-11-28 och styr ombyggnaden av `formengine/`.

## Kontext
Propsbot är en live produktionsbot (cron var 10:e minut via `.github/workflows/bevaka.yml`,
riktiga Telegram/ntfy-notiser, publicering till `data`-grenen → Sheet) vars kärnlogik är
byggd kring CLV/edge mot marknaden (`clv_signal.py`, `skarp_clv.py`, `skarp_bakat.py`,
`oddsvakt.py`, CLV-rader i `msg.py`). Beslut: lämna CLV/edge-jakt helt och bygga en ny
motor som enbart värderar spel utifrån historisk träffsäkerhet, förväntade minuter/speltid,
skade- och rotationskontext och matchbild – med en strikt 2-/3-legs parlaymotor och låg
fractional Kelly med hårda tak.

Beslutat i dialog med användaren:
- **Sporter:** NBA + fotboll + NHL byggs **alla direkt** (NHL återinförs trots att den
  stängdes av 12/11 för hög marginal mot Kambi – marginalen omvalideras mot de bolag som
  faktiskt används innan NHL-ben går live).
- **Bolag:** Paf (~90 % av spelet), Svenska Spel, ATG. Allt kontrolleras noga – riktiga
  pengar ligger på dessa tre.
- **Återbruk:** Ny modulstruktur/namngivning, inget CLV-språk eller CLV-kopplad kod kvar –
  men ren sport-agnostisk matte (devigging, kalibreringskurvor, walk-forward-split,
  Poisson/NB-över-sannolikhet, blowout-minutmodell) porteras in omskriven och nytestad,
  inte återuppfunnen från noll.
- **Gammal data:** Arkiverad i branchen `archive/clv-era-data-2026-11-28` (snapshot av
  `data`-grenen som den såg ut 2026-11-28, inkl. `benlogg_avgjorda.json`, `bokforing_*.json`,
  `espn/*`, `diagnos/*`, `site/csv/*`). Den **skarpa `data`-grenen rensas inte förrän vid
  skarp övergång (Fas 6)** – den gamla boten kör fortfarande live däremellan och måste
  fungera utan avbrott tills `formengine` är shadow-validerad.
- **Lansering:** Shadow/dry-run-period med full insyn i allt motorn tar fram (inga riktiga
  notiser/insatser) innan den kopplas in i `bevaka.yml` på riktigt.
- **Namn:** Arbetsnamn **"Formmotorn"**, paket `formengine/`.

## Mål
En ny motor (`formengine/`) som för NBA, fotboll och NHL rankar och staplar
**singlar** (uppdaterat beslut 2026-11-28, se Fas 3 – ursprungsplanen var enbart
2-/3-legs parlayer), poängsatta på träffsäkerhet/förväntade minuter/skaderotation/
matchbild (ingen CLV/edge/closing-line-logik eller -terminologi någonstans i kod
eller notiser), staplade med låg fractional Kelly och hårda tak per ben och per dag
– körd mot Paf/Svenska Spel/ATG, lanserad i full insyn-shadow-läge innan skarp drift.
Parlaybyggaren (2-/3-legs) finns kvar som valfritt tillägg, inte huvudprodukten.

## Kritisk diagnos
- Repot är inte ett tomt blad: `propsbot/quant/` har kalibrering (Platt/isotonisk),
  dispersion (negbinom), walk-forward-split och Kelly-matte som i grunden är ren statistik,
  inte CLV-specifik. `propsbot/nba_minutes.py` har en fristående blowout-riskmodell
  (`p_blowout`, `blowout_minutes`) och `propsbot/player_model.py` har Poisson/NB-över-
  sannolikhet (`poisson_over`, `nb_over`, `prob_over`) – värda att porta rent.
- CLV/edge-logiken är koncentrerad och identifierbar: `clv_signal.py`, `skarp_clv.py`,
  `skarp_bakat.py`, `oddsvakt.py`:s larm-trigger, `parlays.py`:s anrop till
  `quant_kelly.stake`, CLV-raderna i `msg.py`, samt `evaluate.py`:s `clv_pp`/`promote`.
  Går att rensa bort riktat.
- Dagens parlaybyggare (`parlays.py:62`) tillåter 2–4 ben och saknar helt
  korrelationskontroll – måste byggas nytt oavsett återbruksbeslut.
- Insatslogiken har redan glidit från CLAUDE.md:s dokumenterade platta "tier/enhet"-modell
  till kontinuerliga kr-belopp (commits 28/11) – nya staking-modulen räknar rakt i
  bankroll-%, ingen återinförd tier/enhet-abstraktion.
- Kodens bolagsadaptrar (Kambi/Pinnacle/Odds API) mappar inte uttryckligen mot de verkliga
  bolagen (Paf/Svenska Spel/ATG). `data`-grenens `diagnos/kambi_paf_*` och
  `diagnos/kambi_svenskaspel_*` visar att Paf och Svenska Spel redan nås via Kambis
  plattform i dagens kod – återanvänds som referens för adapter-spiken, inte rakt av.
  ATG saknar motsvarande diagnosfil och behöver en egen spike.
- NHL stängdes av för en specifik, dokumenterad kvantitativ anledning (för hög marginal
  mot Kambi). Att bygga den tillbaka kräver att marginalen omtestas specifikt mot
  Paf/Svenska Spel/ATG.

## Valt upplägg + förkastade alternativ
**Valt:** Ny paketstruktur `formengine/` med helt ny namngivning/filosofi. Ren matematik
(devig, kalibrering, walk-forward-split, blowout-minuter, Poisson/NB-över) porteras in
omskriven och nytestad under nya namn; all CLV-kopplad logik, triggning och notistext
skrivs bort helt. Lansering i shadow-läge med fullständig loggning innan skarp inkoppling
i `bevaka.yml`. Gammal historik arkiverad (branch `archive/clv-era-data-2026-11-28`),
skarpa `data`-grenen rensas först vid cutover. Alla tre sporter byggs från start; alla tre
bolag stöds med Paf som primär.

**Förkastat:**
1. *Patcha befintliga moduler på plats.* Förkastat – CLV-logik och "edge"-språk är vävt
   in i `tiers.py`/`msg.py`/`parlays.py`, och användaren bad explicit om en ny motor.
2. *100 % bokstavlig omskrivning av även ren matte.* Förkastat – användaren gav explicit
   mandat att behålla vad som går att behålla; ren matte skrivs om rent och nytestat
   under nya namn, återuppfinns inte i onödan.
3. *Direkt hård övergång samma dag.* Förkastat – användaren valde shadow-period med full
   insyn.
4. *Hålla NHL utanför tills vidare.* Förkastat – användaren valde att bygga alla tre
   sporter direkt; risken hanteras genom specifik marginal-omvalidering innan NHL-ben
   går live.
5. *Rensa `data`-grenen direkt nu.* Förkastat av mig som genomförande-detalj (ej user-
   vald) – boten kör fortfarande skarpt på den grenen och skulle bara återskapa gamla
   data på nästa cron-körning. Rensningen hör till Fas 6, efter cutover.

## Risker
- **Verklig pengarisk:** Tre skarpa bolag (Paf 90 %, Svenska Spel, ATG) – buggar i
  Kelly/stake-tak kan kosta riktiga pengar. Mitigering: shadow-period, hårda tak i kod
  (inte bara konfig), enhetstester på all stake-matte innan något kopplas till notiser.
- **NHL-återkomst:** Risk att återinföra samma marginalproblem som 12/11. Mitigering:
  explicit marginal-check mot de tre faktiska bolagen innan NHL-ben tillåts.
- **Avbrott i den körande boten:** Fas 0–5 får inte störa dagens live-drift (notiser,
  `data`-gren, Sheet). Mitigering: `formengine` byggs som fristående paket som inte
  importeras av `propsbot/__main__.py`/`bevaka.yml` förrän Fas 6.
- **Bolagsadaptrar okända för ATG:** Paf/Svenska Spel verkar nås via Kambi idag (se
  `diagnos/kambi_paf_*`), ATG saknar motsvarande spår. Mitigering: tidig, egen
  adapter-spike för ATG innan resten av byggplanen låses i detalj.
- **Korrelationsmodellering är heuristisk:** Risk för missad korrelation mellan ben.
  Mitigering: konservativa, konfigurerbara regler + dokumenterad begränsning.
- **Borttappad marknadssanity-check:** Utan CLV tappas en billig "håller marknaden med
  oss"-signal. Mitigering: kalibrering (Platt/isotonisk) + log-loss/Brier/ECE-backtest
  blir huvudmått på modellkvalitet istället för CLV.

## Byggplan
0. **Arkiv & scaffolding** ✅ *(klar)* – Snapshot av `data`-grenen i branchen
   `archive/clv-era-data-2026-11-28`. Skelett för `formengine/` med gemensamt schema
   (`Game`/`Team`/`PlayerStatus`/`PropLine`/`Odds`/`InjuryStatus`/`GameLog`/`Leg`) för
   NBA/fotboll/NHL. Gamla planeringsdokument flyttade till `docs/archive/`.
1. **Dataadaptrar** ✅ *(matchlistor, NBA-props, skadestatus, NBA-gamelogs – klart)* –
   `KambiAdapter` (Paf/Svenska Spel/ATG, samma öppna flöde, bekräftat mot
   `diagnos/`-filerna på data-grenen) och `EspnAdapter` (NBA/NHL/fotboll-schema +
   skadestatus + lagets avslutade matcher + boxscore). `nba_boxscore.py` omvandlar
   ESPN:s boxscore till `GameLog` (bas-stats + pra/pr/ra/pa) och komponerar en
   konkret `logs_provider` (`recent_game_logs_for_team`) åt `pipeline/engine.py`.
   Fotboll har nu samma täckning (`football_markets.py`, `football_boxscore.py`,
   minuter via bytesklockan). **Hockey (NHL) är byggt men OVERIFIERAT** –
   `nhl_markets.py`/`nhl_boxscore.py` finns, men NHL togs bort ur repot 12/11 innan
   ombyggnaden, så det finns ingen lokal referenskod att bekräfta Kambi-etiketter
   eller ESPN:s boxscore-schema mot. Antagandet (samma mall som NBA) måste stämmas
   av mot ett riktigt NHL-event innan det används i en shadow- eller skarp körning.
2. **Statistikmotor per sport** ✅ – `hit_rate.py`, `minutes.py` (portering av
   `p_blowout`/`blowout_minutes` + ny back-to-back/lagkamrat-omfördelning),
   `injury.py`, `stability.py`, `count_stats.py` (portering av `poisson_over`/
   `nb_over`) med `football.py`/`hockey.py` ovanpå, `evaluate.py` som binder ihop allt
   till `Leg`. **Ej porterat:** `devig.py`/`calibration.py` – bedömdes inte nödvändiga
   för kärnlogiken och är avsiktligt uteslutna för att hålla scope rimligt; läggs till
   om/när backtest-kalibrering mot verkligt facit blir nästa steg.
3. **Parlaymotor** ✅ *(finns, men inte längre huvudläget)* – `quality_gate.py`,
   `correlation.py` (samma match/spelare utesluts), `builder.py` (enbart 2-/3-legs,
   `ValueError` på allt annat, rankat/begränsat efter en riktig körning gav 585 000
   kombinationer ur 849 ben - se risklistan). **Beslut 2026-11-28:** efter en riktig
   shadow-körning beslutade användaren att **singlar är huvudläget**, inte parlayer -
   lättare att utvärdera om modellen håller (ett ben, ett utfall) och användaren
   bygger själv ihop en parlay hos sitt bolag om hen vill. `pipeline/engine.py`
   staplar nu de `max_singles` (standard 20) mest övertygande kvalificerade benen
   som singlar; parlaybyggaren körs bara om `include_parlays=True` sätts explicit.
4. **Staking** ✅ – `kelly.py` (låg fractional Kelly + hårda tak), `config.py` läser
   `formengine_kelly_fraction`/`formengine_max_stake_fraction_per_parlay`/
   `formengine_max_daily_exposure_fraction` ur `settings.json` (tillagda, dokumenterade
   i PARAMETRAR.md), `parlay_stake.py`.
5. **Rapportering/shadow** ✅ *(mekanik klar, period ej startad)* – `format.py`
   (CLV-fritt meddelandeformat), `shadow_log.py` (loggar ALLA ben, kvalificerade och
   avslagna, till lokala CSV:er – rör aldrig `data`-grenen), `shadow_notify.py`
   (`[SHADOW]`-prefix, skickar bara via en explicit injicerad sender – ingen riktig
   Telegram/ntfy-koppling gjord). `pipeline/engine.py` kopplar samman hela cykeln,
   testad med fejkade providers. **Shadow-perioden för NBA är nu faktiskt igång** –
   `.github/workflows/formengine_shadow.yml` körs var 30:e minut, hämtar riktig
   data från Paf/Svenska Spel/ATG (Kambi) + ESPN via `pipeline/live_nba.py` och
   `pipeline/run_shadow.py`, loggar till ett workflow-artefakt (`shadow_output/`,
   90 dagars sparande) och skickar valfritt `[SHADOW]`-notiser via en egen
   ntfy-topic (`formengine_shadow_ntfy_topic`, tom som standard – ingen push
   skickas förrän den sätts). Rör inte `data`-grenen eller `bevaka.yml`.
   Känd förenkling: `minutes_provider` i `live_nba.py`/`live_football.py`/
   `live_hockey.py` använder bara ett enkelt medelvärde av senaste 5 matchernas
   minuter, inte den fulla blowout-/B2B-/lagkamrat-modellen i `stats/minutes.py`
   – det kräver matchbildsdata som inte är ihopkopplad än.
   **Fotboll och hockey körs nu också i shadow-workflowet** (sedan 2026-11-29)
   – `pipeline/live_football.py` (Kambi all-ligor + ESPN över flera ligakoder:
   eng.1/esp.1/ger.1/ita.1/fra.1/uefa.champions/swe.1) och `pipeline/live_hockey.py`
   (samma mönster som NBA, men **OVERIFIERAD** mot riktig NHL-data – ingen lokal
   referenskod fanns kvar efter att NHL togs bort 12/11). `run_shadow.py` kör nu
   alla tre sporter i samma invocation, var sin cykel, loggade i samma CSV:er med
   en ny `sport`-kolumn sist (så gamla rader utan kolumnen och Sheet-formler som
   pekar på kolumnbokstäver inte går sönder). Ett nätverksfel i en sport stoppar
   inte de andra. Hockey-utdatan måste läsas extra noga innan den litas på –
   samma mönster som avslöjade tre verkliga buggar i NBA-kopplingen.

   **Riktig bugg hittad i första körningen (2026-11-29):** CI-jobbets
   `timeout-minutes: 15` räckte inte – fotbollscykeln (Kambis "football/all"
   omfattar avsiktligt ALLA ligor globalt, användaren spelar bredare än
   toppligorna) hann bara logga 62 ben innan jobbet avbröts
   (`conclusion: cancelled`), och hockey hann aldrig starta den cykeln.
   Ingen data gick förlorad (spara-steget har `if: always()` och ben loggas
   ett i taget vartefter, se `engine.py`), men täckningen blev ojämn.
   Åtgärdat: `timeout-minutes` höjt till 25, och `run_shadow.py` kör nu
   NBA och hockey (billiga, en liga var) FÖRE fotboll (den dyra, breda
   skanningen) så de två förstnämnda alltid hinner klart även om fotboll
   blir avbruten igen.

   **Samma bugg kvar efter höjningen (andra riktiga körningen, 2026-11-29):**
   25 minuter räckte inte heller - NBA och hockey loggade 0 ben (troligen
   inga matcher i fönstret just då, inte ett fel), och fotboll ensam åt
   hela budgeten (168 ben, fortfarande `cancelled`). Grundorsaken var inte
   bristande tid utan att `JsonClient.get` (adapters/http.py) är helt
   sekventiell - varje enda Kambi/ESPN-anrop väntar artighetspausen
   (`min_interval_s=0.35s`) OCH hela nätverks-RTT:n innan nästa får starta,
   och Kambis "football/all" (alla ligor globalt, med avsikt) + full
   ESPN-historik per lag blir lätt flera hundra sådana anrop. Dessutom
   börjar varje CI-jobb med en TOM disk, så `JsonClient`:s egen 30-min-TTL-
   cache var meningslös över körningsgränsen - varje körning betalade hela
   nätverkskostnaden på nytt. Åtgärdat utan att minska omfattningen (alla
   ligor behålls - användaren spelar bredare än toppligorna, t.ex. MLS):
   `JsonClient.get` paceas nu via ett lås runt bara väntetids-kontrollen
   (fortsatt lika artig mot Kambi/ESPN - samma minsta mellanrum mellan
   anropsSTARTER, globalt över trådar), medan `engine.evaluate_candidate_legs`
   och `live_football.build_logs_and_minutes` nu hämtar per match/lag i en
   liten trådpool (6 trådar) - ren I/O-väntan överlappas i stället för att
   staplas. `formengine_shadow.yml` cachar nu `.cache_formengine_espn`
   mellan CI-körningar (actions/cache, unik nyckel -> alltid restore-keys-
   fallback; `JsonClient`:s egen mtime-koll avgör fräschhet så en gammal
   cache är ofarlig).

   **Fortfarande avbruten efter trådpoolen (tredje riktiga körningen,
   2026-11-29):** 189 ben loggade, fortfarande `cancelled`. Den riktiga
   grundorsaken var aldrig nätverkslatens - det var `min_interval_s`
   (artighetspausen) i sig, som gäller globalt per anropsSTART oavsett
   trådantal. Med alla ligor globalt (användaren vill ha full bredd, t.ex.
   MLS) blir antalet Kambi-anrop (matcher × 3 bolag) stort nog att även en
   perfekt överlappad väntetid inte räcker - paceringen ensam närmar sig
   25 minuters-gränsen. Presenterade tre alternativ för användaren
   (lätta på paceringen / egen längre CI-budget / smalna av ligorna igen /
   dela upp över flera körningar) - användaren bad om en rekommendation,
   fick **dela upp över flera körningar** (ingen ökad risk mot Kambi, ingen
   minskad bredd) och valde den. Löst genom liga-rotation: hela
   liga-universumet (topp-5 + `settings.json`:s `playable_books`, 22 ligor
   i ESPN-kod, `live_football.ESPN_LEAGUES`) delas upp i 4 "shards" baserat
   på väggklockan (`current_shard_leagues()`, inget sparat tillstånd
   behövs mellan CI-körningar) - varje 30-minuterscykel täcker bara EN
   shard, så full bredd (inklusive MLS) täcks över ~2 timmar i stället för
   varje cykel. `build_games_provider` filtrerar nu Kambis matcher mot den
   här cykelns shard INNAN props hämtas (annars hade hela vinsten ätits
   upp), inte bara i historik-uppslaget.

   **Fjärde riktiga körningen (run 46217420659, 2026-11-29) - FÖRSTA
   LYCKADE:** `conclusion: success`, ~31 min totalt (checkout+cache+cykel+
   commit). Riktiga, rimliga rader loggade för både NBA (Dylan Harper,
   James Harden, Giannis m.fl., hit rate 0,65-1,0, sample size 8-20) och
   fotboll (Bundesliga-spelare: Patrik Schick, Igor Matanovic m.fl.) -
   singlar med vettiga stake-belopp (~0,3 % av kassan, under taket).
   Hockey loggade 0 ben än - troligen inga NHL-matcher i Kambis
   30-timmarsfönster just då (ingen krasch, `games_provider` returnerar
   tomt rent), inte nödvändigtvis ett fel - följs upp om det kvarstår
   över fler cykler. Shadow-perioden för alla tre sporter är nu igång
   på riktigt.
6. **Skarp övergång & upprensning** ⏳ *(medvetet inte gjort ännu)* – Att koppla in
   `formengine` i `bevaka.yml`, rensa den skarpa `data`-grenens ledger/CSV-state och ta
   bort CLV-modulerna (`clv_signal.py`/`skarp_clv.py`/`skarp_bakat.py`/CLV-larmet i
   `oddsvakt.py`/gamla `parlays.py`) kräver per planen ovan en genomförd shadow-period
   och ett separat godkännande – boten kör fortfarande skarpt på `main`/`data` och ska
   göra det tills vidare. Detta steg är alltså inte klart och ska inte köras förrän
   shadow-resultaten är granskade.
   **Beslutat i förväg (2026-11-28):** formengine ska vid skarp övergång återanvända
   den befintliga `TELEGRAM_TOKEN`-hemligheten och Telegram-gruppen/-grupperna, inte
   skapa en ny bot/grupp från scratch. Exakt kanaluppdelning (samma struktur som
   `main`/`tier`/`live`/`oddsvakt`, eller en egen kanal i samma grupp) är inte beslutad
   än - avgörs närmare cutover.

## Verifiering
- Enhetstester per modul vartefter den byggs (`pytest tests/formengine/test_x.py -q`),
  hela sviten en gång före varje commit – aldrig skrivning till skarpt Sheet/`data`-gren
  eller riktig Telegram-sändning från tester.
- Parlaymotor: tester som explicit avvisar 1-legg och 4+-legg, samt kända korrelationsfall.
- Staking: tester som verifierar hårda tak (per parlay och dagligt) aldrig kan överskridas.
- Shadow-period: manuell granskning av ett urval loggade ben mot ESPN/bolagsdata innan
  något kopplas till skarp drift.
