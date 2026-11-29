# Modellaudit: propsbot vs. branschstandard (NBA/NHL/Fotboll)

Status: **utkast för godkännande - inga produktionsfiler ändrade.** Detta dokument
är resultatet av en kartläggning (tre parallella scout-agenter + egen granskning
av `propsbot/quant/` och Sheet/Pages-pipelinen), inte en ändring av koden.

**Uppdatering 2026-11-29 (efter denna audit skrevs):** `formengine/` (se nästa
stycke) skrotades och arkiverades samma dag. Avsnitten nedan som beskriver
`formengine/` beskriver alltså en kod som inte längre finns i den aktiva
koden - full historik finns kvar i git (commit `05f85ca4b` är den sista med
`formengine/` intakt) och den faktiska insamlade skuggdatan finns kvar på
`shadow-data`-grenen, orörd. Se `docs/archive/PLAN_FORMENGINE_SHADOW_2026-11.md`.

Omfattning: den ÄLDRE produktionsboten i `propsbot/` (den som faktiskt kör
`bevaka.yml` och publicerar till `data`-grenen/Sheet idag). `formengine/`
(det nya, separata shadow-systemet från 28-29/11) är inte samma system och
tas upp separat under NHL, eftersom det är den enda plats NHL-kod finns kvar.

## 1. Nuläge: vad propsbot faktiskt gör idag

### NBA
- **Data:** Enbart ESPN:s öppna API - spelar-boxscore (MIN/PTS/REB/AST/3PT/STL/BLK/start),
  lagschema + back-to-back, skadelista (`nba_model.py`, `news.py`), resultat/rättning.
  Odds från Kambi + Pinnacle + The Odds API, DK-spelarodds via ESPN. Ingen pace-källa
  från API - tempo räknas ur boxscore (FGA + 0,44·FTA − OREB + TO).
- **Matte:** Exponentiell decay per match, EN delad halveringstid (6 matcher, fönster
  12 matcher) för ALLA stats - ingen stat-specifik halveringstid, inget Kalmanfilter.
  Rate/minut = viktad summa + lagprior (60 min). Minuter = viktat snitt, krympt mot
  6 min. Väntat värde = min(42, minuter+omfördelade skademinuter) × takt ×
  motståndarfaktor (klippt [0,92; 1,08]). Skuggbetyg: helsäsong, halveringstid 25.
- **Fördelning:** Negativ binomial (varians μ+μ²/r), egna `NB_R` per marknad
  (points 15, rebounds 10, assists 10, threes 8, steals 30, blocks 15). Pinnacle-
  kombinationer med korrelation (COMBO_RHO).
- **Skador/rotation:** Out → minuter omfördelas till friska. Questionable/DTD → −10 %
  minuter. B2B → ×0,97. Lagkamrat-nyhet håller i 45 min innan den används.
- **Extern baseline:** INGEN. Noll träffar på DARKO, EPM, stats.nba.com, nba_api.

### NHL
- **Produktion (`propsbot/`):** Helt borttagen 12/11. Enda kvarvarande spår är en
  städlista i `propsbot/__main__.py:93-94` (rensar gamla NHL-filer) - ingen aktiv kod.
- **Shadow (`formengine/`, nytt denna vecka, OVERIFIERAT):** Kambi (`icehockey/nhl`)
  + ESPN (`hockey/nhl`). Boxscore-parsern plockar bara G/A/PTS/SOG/TOI - **inga
  målvaktsräddningar, ingen målvaktsmarknad alls**. Det finns en färdig
  rate-per-60/opponent-factor/Poisson-modell i `formengine/stats/hockey.py`, men
  den är **inte kopplad till live-flödet** (`live_hockey.py` använder bara ett platt
  5-matchssnitt av istid - ingen rate-beräkning alls just nu). **Hittad bugg:**
  `logs_provider` i `live_hockey.py` filtrerar inte på `market` - blandar mål/
  assist/poäng/skott om något bygger vidare på den. Ingen xG, ingen shot quality,
  ingen GSAx, inget B2B/vila (en generisk `back_to_back_minutes`-funktion finns i
  `stats/minutes.py` men anropas inte från hockey).

### Fotboll
- **Matchlinjer (1X2/totals/AH):** Ingen egen modell - Pinnacles devigade pris är
  facit, edge = p_pinnacle × Kambi-odds − 1. Lambdas anpassas mot MARKNADEN
  (Pinnacles egna 1X2/total), inte mot historiska mål.
- **Spelarprops:** Två parallella vägar. (a) Kambis Poisson-takt skalas med
  Pinnacles väntade mål (marknadselasticitet). (b) En egen modell finns
  (`player_model.py`): per-90-takt ur ESPN-historik, Poisson för mål/assist, NB
  för skott, blandad med marknaden (`model_weight` default 0,25).
- **Fördelning:** Poisson-grid UTAN tau-korrigering (noll träffar på
  tau/rho/dixon i hela repot) - alltså inget Dixon-Coles. NB finns för hörnor
  och fouls (datainsamling, inga notiser enligt docstrings).
- **Extern rating:** INGEN ClubElo/Elo/Understat/fbref/statsbomb - bara probes,
  inte kopplade. `strength.py` är en insatsrankning, inte en lagstyrka, och dess
  marknadsvikt är 0 sedan 15/11.
- **Startelva:** Fungerar faktiskt - `fb_minutes.py` har CONFIRMED_XI/BENCH/
  UNKNOWN-status med spärr (`lineup_required=True` för props, 55 min fallback-väntan).
- **Rättat efter närmare granskning (var INTE en bugg):** `strength.py`:s
  `U = 0,002` och `live.py`:s egna `UNIT = 0,002` är ett internt skalfaktor-
  implementationsdetalj som aldrig ändrades - och ska inte ändras. Den riktiga
  insatsen (`live_stake`/`d.stake`, en andel av kassan) räknas likadant som
  innan 24/11. Det som ändrades 24/11 var bara VISNINGS-enheten: notisens
  `u_new = u_old × 0,2` (`free_scan.py:679`) omskalar bara den VISADE
  enhetssiffran så den läses rätt under den nya "1u = 1 %"-konventionen -
  den faktiska risken per spel är orörd. CLAUDE.md:s "1u = 1 %" beskriver
  alltså visningskonventionen, inte en ändrad risknivå. Ingen kodändring
  behövs eller rekommenderas här.

### Delad matte-infrastruktur (`propsbot/quant/`, sport-oberoende)
Redan på plats och mer sofistikerad än CLV-eran antydde: devigging (power/
proportionell/Shin), NB-dispersionsskattning (momentmetod mot prior),
Platt+isotonisk kalibrering, **korrekt walk-forward-CV med embargo** (grupperar
per match så korrelerade ben aldrig delas mellan tränings-/valideringsset),
valfri LightGBM-residual ovanpå marknadens egen logit, ¼-Kelly med
korrelationsavdrag och tak. `fb_rates.py`/`fb_context.py`/`fb_minutes.py` är
redan en DARKO-liknande metodik (decay-viktad per-90-takt krympt mot
positions-/ligaprior) - men bara för FOTBOLL, inte NBA (NBA:s decay-logik i
`nba_model.py` är en separat, egen implementation).

### Sheet/Pages-pipeline
CSV:er publiceras från `data`-grenen (`site/csv/*.csv`) via `bevaka.yml`.
Google Sheet (`sheet/propsbot_ark.gs`) läser dem via `IMPORTDATA(...&v=timestamp)`
(cache-busting) och bygger kort/tabeller/diagram med Apps Script.

## 2. Realistiska uppgraderingar (med nuvarande stack + gratis publika källor)

### NBA
1. **Stat-specifika halveringstider (hög prioritet, billigt):** idag delar ALLA
   stats samma halveringstid (6). DARKO:s kärnidé - snabb decay för minuter/
   usage, långsam för träffprocent/effektivitet - går att införa genom att
   byta EN konstant till en dict per stat i `nba_model.py`, kalibrerad med den
   redan existerande `walk_forward.py` mot varje stats egen Brier-score. Ingen
   ny datakälla behövs.
2. **Formalisera som Kalmanfilter (medel, billigt):** dagens handgjorda
   exponentiella vikter kan skrivas om som ett riktigt Kalmanfilter (processbrus
   = match-till-match-varians, mätbrus = urvalsvarians från spelade minuter) -
   en matte-refaktorering av befintlig logik, inte en ny pipeline.
3. **Extern DARKO/EPM-baseline:** AVRÅDS för nu. DARKO har ingen stabil, officiell
   gratis-feed vi kan lita på långsiktigt (format/tillgänglighet har ändrats
   historiskt); EPM:s lineup-justering kräver femmannalineup-data i en
   detaljnivå ESPN:s publika API inte ger gratis. Den befintliga
   motståndare-per-position-proxyn i `nba_factors.py` är en rimlig
   lågkostnads-ersättning redan på plats.

### NHL
1. **Rättat efter närmare granskning:** `stats/hockey.py` är INTE ett bortglömt
   quick-win att "bara koppla in" - `evaluate_leg` (`stats/evaluate.py`) använder
   ren empirisk träffandel (`hit_rate.py`) för ALLA tre sporter, och
   `stats/football.py` är LIKA oanvänd som `stats/hockey.py`. Det är ett
   medvetet, enhetligt designval i formengine (hela poängen var att lämna
   parametriska modeller för ren historisk statistik), inte en NHL-specifik
   lucka. Att införa ett eget rate/60-Poisson-spår för NHL (eller lägga till
   kontextmultiplikatorer generellt) är en RIKTIG arkitekturändring som
   förtjänar sin egen Mål/diagnos/plan-presentation - inte något att bulta in
   under ett brett godkännande.
2. **Ingen `logs_provider`-bugg kvar att fixa:** `live_nba.py`, `live_football.py`
   OCH `live_hockey.py` har alla exakt samma mönster (`logs_provider` ignorerar
   `market`-parametern) - inte ett hockey-specifikt missat marknadsfilter.
   `hit_rate.hit_rate_windows` filtrerar redan internt på `stat`, så det är
   konsekvent och ofarligt i alla tre, inte en bugg att fixa.
3. **MoneyPuck publika CSV:er (hög prioritet för xG):** MoneyPuck erbjuder
   faktiskt GRATIS nedladdningsbara CSV:er (skater/goalie/team xG och
   skottdata) - det är rimligt att hämta DESSA färdiga xG/GSAx-tal direkt
   istället för att bygga en egen xG-modell från grunden (som kräver
   skottkoordinat-data vi inte har gratis från ESPN). Används som en
   kontextmultiplikator ovanpå vår egen volymmodell - samma arkitektur som
   `fb_context.py` redan använder för fotboll.
4. **Mål­vakt/GSAx-lite:** ESPN:s NHL-boxscore innehåller normalt
   räddningar/skott-mot för målvakter i samma svar som redan hämtas - lägg till
   en parser i `nhl_boxscore.py`, kombinera med MoneyPucks GSAx för en riktig
   målvaktssignal (idag finns ingen målvaktsmarknad alls).
5. **B2B/vila:** koppla in den redan skrivna (men oanvända) `back_to_back_minutes`
   från `stats/minutes.py` - samma mönster som NBA:s ×0,97.
6. **RAPM/GAR per specialsituation (Evolving Hockey):** AVRÅDS för nu - kräver
   powerplay/boxplay-upplöst play-by-play och en regression över hela ligan
   över säsonger. Inte rimligt med dagens gratis-endpoints.

### Fotboll
1. **Dixon-Coles tau-korrigering - IMPLEMENTERAD som opt-in (2026-11-29):**
   `dixon_coles_tau()` + ett `rho`-argument på `_outcome_probs()` i
   `propsbot/market.py`, default `rho=0,0` (exakt tidigare beteende,
   bevisat identiskt i test). Testad mot referensformeln och mot den
   empiriskt korrekta riktningen (negativt rho höjer P(0-0)/P(1-1)) -
   se `tests/test_market.py`. **INTE påslagen i skarp drift** - `rho` måste
   skattas mot vår egen historik innan den sätts till något annat än 0, annars
   gissar vi en magisk konstant på riktiga pengar. Nästa steg (kräver eget
   godkännande): skatta `rho` per liga ur historiska resultat, validera med
   `quant/walk_forward.py` innan den eventuellt kopplas in i `lambdas_from_1x2_total`.
2. **Egen tidsviktad lagstyrka (medel, meningsfullt):** idag är Pinnacles egna
   odds HELA grunden för matchlinje-lambdas (ingen egen historik-anpassning).
   En riktig decay-viktad attack-/försvarsstyrka per lag (samma mönster som
   `fb_rates.py` redan gör på spelarnivå, bara på lagnivå) går att bygga med
   data vi redan hämtar (mål gjorda/insläppta via samma ESPN/fotmob-flöden).
3. **ClubElo (lätt, billigt):** `api.clubelo.com` är gratis, nyckel-fri, en
   rad-per-lag-per-datum. Enkel endpoint att lägga till som ytterligare
   kontextmultiplikator eller som prior till lagstyrkemodellen ovan.
4. **xG-matad Dixon-Coles:** STRÄCKMÅL, inte ett första steg. Skulle kräva en
   gratis xG-källa på matchnivå (t.ex. Understat, som historiskt bara gått att
   skrapa inofficiellt - samma risk-mönster som Kambis inofficiella flöde:
   ingen SLA, kan brytas utan varning). Rekommenderas bara som en valfri,
   failsafe sekundärsignal längre fram - inte en hård beroende.
5. **Dokumentationsfix (lätt, oberoende av modellarbete):** räta ut
   `strength.py`:s 0,2 %-kommentar mot CLAUDE.md:s 1 % - risk för felaktiga
   insatsantaganden annars.

## 3. Valideringsmått (ersätter kort sikt-W/L)

Infrastrukturen finns REDAN till stor del: `quant/walk_forward.py` (korrekt
grupperad/embargo-skyddad walk-forward-CV) och `quant/calibration.py`
(Platt + isotonisk). Det som sannolikt saknas (bör verifieras konkret innan
kodändring, inte antas här) är en STÅENDE rapport som visar:
- **Brier score / log loss** per sport, rullande fönster.
- **Kalibreringskurva** (hit rate vs. implicerad sannolikhet), inte bara
  träffprocent i absoluta tal.
- Minst ~150 avgjorda per grupp innan ett mått får påverka trösklar - matchar
  CLAUDE.md:s befintliga regel, som redan FÖRUTSÄTTER att denna typ av
  spårning finns.

Förslag (inte genomfört): en ny `site/csv/kalibrering.csv` beräknad från
`quant/evaluate.py` (inte granskad i detalj ännu - kontrollera vad den redan
gör innan något byggs om), plus en Sheet-flik, på ett rullande fönster.

## 4. Godkännande krävs innan något av detta kodas

Inget i detta dokument har ändrat någon produktionsfil. Innan jag rör
`propsbot/`, `formengine/`, `settings.json`, Sheet-skriptet eller workflows
för att genomföra något av ovanstående vill jag ha ditt godkännande - helst
per punkt (t.ex. "kör Dixon-Coles-tau + NHL-ihopkoppling, vänta med resten").

**Ej verifierat av scout-agenterna** (läsning av kod, inga nätverksanrop/tester
körda): om settings.json:s flaggor (`model_weight`, `nba_model_weight`,
`lineup_required` m.fl.) faktiskt är påslagna i produktion, exakt vad
`quant/evaluate.py` redan rapporterar, och om `json_source.py`:s xG-flöde i
`form.py` är aktivt. Bör stämmas av innan prioritering låses.
