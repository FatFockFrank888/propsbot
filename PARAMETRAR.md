# Propsbot – alla parametrar

Genereras från de värden boten använder (`python -m propsbot parametrar`).

## Gemensamt

| Parameter | Värde | Förklaring |
|---|---|---|
| A/B/C Tier | på | Ersätter Official Bets (18/11). Varje bokfört spel (LIVE, regelspel, skuggspel; props och sides; fotboll och NBA) hamnar i den högsta nivå det klarar. Ett spel per spelare och match. Nivåerna rättas var för sig (fliken Tier-resultat). |
| C Tier | edge ≥ 4 %, odds 1,40–6,50 | Edge och statistik talar för spelet. Inga hårda spärrar (skadelista out/doubtful, startelva, orimlig edge, avvikande pris) och inget sharp money mot oss. Edge över 25 % räknas inte. Bara bokföring: visar om kraven för B/A är för skarpa. |
| B Tier | C + edge 5 %–20 %, odds 1,60–6,00 | Fokus på CLV: Pinnacle (eller DraftKings där Pinnacle saknar marknaden) som referens, oddset har inte fallit, ingen annan skarp källa säger emot, Pinnacles gräns räcker, förväntad CLV ≥ 0 där den finns. Spelas, notis. |
| A Tier | B + alla parametrar, odds 1,60–3,50 | NBA: klarar LIVE-kraven (se NBA nedan). Fotboll: klarar alla regler (regelspel). Spelas. |
| Notiser för nya spel | **AV** (`tier_notify: []`) sedan 2026-11-28 | Stängdes av på användarens begäran under formengine-ombyggnaden (docs/PLAN.md) - boten fortsätter skanna, klassa och bokföra som vanligt (Sheet/CSV påverkas inte), bara push-notisen för nya A/B-spel är avstängd. Var annars: en notis per nytt spel i A och B Tier (rubrik "A TIER …" / "B TIER …") i en egen ntfy-kanal (tier_ntfy_topic). |
| Livenotiser (Mina spel) | propsbot-live-28c022 | Plingarna under match för dina spel (mål, straff, rött kort, returer, poäng, vunnet/förlorat) i en egen kanal (live_ntfy_topic), så att den kan ha ett eget ljud i ntfy-appen. |
| Insats (A/B) | 15–45 kr, ¼ Kelly-skalad (28/11) | Ersätter flata 1–3u. ¼ Kelly (tak 2 % av kassan) skalas linjärt 15→45 kr. Taket är 45 kr bara vid gamla maxbet-villkoret (edge 100 %–20 % [`tier_3u_edge`/`tier_3u_max_edge`], Pinnacle som referens, sharp money med oss) – just nu satt så maxbet aldrig triggas (`tier_3u_edge`=1.0), så i praktiken 15–30 kr. Annars 30 kr-tak. `units` (bokföring/Sheet) = kr / (kassa × 1 %). |
| Kelly-styrd insats (A/B/C) | ¼ Kelly, tak 2 % | `kelly_pct`/`kelly_u` räknas per spel och styr nu insatsen (stake_kr) direkt, inte bara skugga. Jämförs i tools/quant_report.py (docs/PLAN.md fas 6). |
| Parlayer | **AV** (`parlay_on: false`) sedan 2026-11-28 | Stängdes av efter upprepade dåliga parlay-pushnotiser på samma match om och om igen. Var annars 2–4 ben, 10–20 kr insats, edge ≥ 8 %, kombinerar redan godkända A/B-spel från OLIKA matcher. Grundorsaken till upprepningen är inte diagnostiserad - flaggan är en medveten nödstopp, inte en fix. Den nya parlaymotorn i `formengine/parlay/` (enbart 2-/3-legs, med korrelationskontroll) körs i shadow-läge och ska ersätta detta helt, se docs/PLAN.md. |
| Tak (A/B) | inga | Inga dags- eller matchbudgetar (18/11): du väljer själv vilka spel du tar. Alla A- och B-spel räknas som spelade. |
| Odds Alert (oddsvakt) | på, läsning var 30 s, 2 läsningar i rad, högst en notis per spel och 10 min | Bevakar Kambi-oddset för A/B-spelen som fått notis (och dina egna bevakningar från webbsidan) fram till start. ✅ BACK UP när oddset är tillbaka på lägsta oddset, ❌ GONE när det fallit under eller spelet är borta. Lägsta odds = max(spela från, odds som ger kravet på edge mot den senaste skarpa sannolikheten). Spel du tagit bevakas inte. Egen Telegram-chatt telegram_chats.oddsvakt (satt). |
| Spelbara bolag | paf | Unibet limiterat (28/11). Svenskaspel/ATG pausade (Apple Pay-strul) – bara Paf spelbart tills vidare. Läses ändå alla (unibet, betmgm, expekt, leovegas, svenskaspel, atg m.fl.) bara för att mäta marginalen/konsensus. |
| Fotboll | på igen (28/11), curerade ligor bara | `use_kambi`, `sides_enabled`, `fouls_enabled` = true (vanliga topligor, `league_words`). `sides_extra_leagues` = false igen samma dag: den hämtar ALLA Kambi-ligor oavsett bolagets licens, och gav ett spel (Belgien/Eerste Nationale, reservlagsliga) som inte fanns att ta på riktiga Paf trots "paf" i datan. |
| Minsta edge (alla spel) | 6 % | edge = sannolikhet × odds − 1. Gäller alla marknader och sporter. |
| Oddsram | 1,40–6,00 | Inga spel utanför. |
| Max oddsfall | 3 % | Inget spel om bästa oddset fallit mer än så från det högsta vi sett (för sent). |
| Sharp money mot oss | 2 procentenheter | Inget spel om den skarpa referensen (Pinnacle/konsensus) rört sig så mycket mot oss efter 30 min. |
| Sharp money med oss | 1.5 procentenheter | Markeras i notisen (⬆). |
| Topp 5 som notis | nej (14/11) | Topp 5 är alltid LIVE-spel som redan fått en LIVE-notis, så en egen topp 5-notis blev en dubblett. Listan finns kvar i fliken Topp 5. |
| Lagnyheter (varje skanning) | NBA: ESPN skadelista · fotboll: startelvan | Out/doubtful, ute eller inte i laget/startelvan = inget spel; questionable markeras. Öppna LIVE-spel kontrolleras igen före start och ger en notis (📰) om spelarens status ändras – och i NBA även när en lagkamrat (minst 15 min/match) blir out efter att spelet lades, med modellens nya speltid, väntat värde och edge vid vårt odds. |
| Orimlig edge | 25 % | Större edge = nästan alltid fel linje, olika regler eller spelaren spelar inte. Inte spelbart. |
| Ett spel per spelare och match | ja, över allt | Över alla marknader, linjer, sidor (över/under), bolag och körningar. Störst edge vinner; det som redan skickats står kvar. |
| Över eller under | den sida som har EV+ | Båda sidor prövas på samma krav. Under kräver en tvåsidig eller skarp referens (annars är marginalen på undersidan okänd). |
| Notiser | nya spel i A/B Tier | En notis per spel, aldrig två på samma spelare i samma match. Misslyckad notis skickas igen nästa körning (före start). |
| Unit (data/LIVE-bokföringen) | 1u = 0,2 % av bankrullen, 1–10u efter styrkan | LIVE-insatsen följer styrkan (samma tal som Topp 5: edge upp till 15 + halva modellens edge + sharp money + 1). Styrka ≤ 7 = 1u, 9,5 = 3u, 11 = 4u, 14 = 6u, 17 = 8u, ≥ 20 = 10u. 10u (2 %) = maxinsats, ett av de starkaste spelen. Radarn visar samma skala. Data- och skuggbokföringen behåller ¼ Kelly (taket 10u). |
| Skuggspel | ≥ 2 % edge, stoppat av en regel | Bokförs och rättas för att se om reglerna kostar eller sparar pengar. Ingen notis. |

## Fotboll

| Parameter | Värde | Förklaring |
|---|---|---|
| Hörnmodell (test) | på | Bara bokföring (bokforing_hornor_test.json), ingen notis, inte i A/B/C. Underlag: football-data.co.uk (hörnor per match, 17 ligor, innevarande + förra säsongen). Väntade hörnor = marknadens förväntan ur Pinnacles 1X2 och mål 2,5 × lagens egna hörnor utöver oddsen (vikt 0,5, halveringstid 120 d, krympning 6 matcher), negativ binomial per lag. Holdout 45 d: Brier 0,2227 mot 0,2258 (bara lagdata). |
| Hörnmodell: testspel | edge 5 %–25 % mot modellen, odds 1,40–6,50, ett per match | Unibets hörnor totalt, lagens hörnor och hörnhandikapp. Kambis pris utan marginal sparas (p_marknad) för att mäta modellen mot marknaden. |
| Status | bara datainsamling (inga notiser) | football_live i settings.json. Pausat 2026-11-07 (on hold) tills vi hittar en skarp källa för fotbollsprops – Kambis marginal ~20 % och ingen referens. Påslaget 2026-11-04. Spelen är regelspelen (alla gemensamma krav); risktak: högst 10u per spel och 5 % per match. |
| LIVE: insats | styrka 1–10u × 0.5, högst 10u per spel | Insatsen följer styrkan som i NBA, men i halv storlek eftersom fotbollen saknar historik med edge och CLV. Går automatiskt upp till full skala när 50 spel med stängning visar positiv CLV (t-gräns som tål upprepad prövning, se nedan), med en notis. |
| Automatisk uppgradering | 50 spel, CLV > 0, t ≥ ~3,7 vid 50 spel (~3,0 vid 500) | Gränsen är tidsoberoende (Robbins, α 0.1 delat på 2 marknader): en marknad utan verklig CLV uppgraderas inte av slump fast den prövas vid varje skanning. Prövas vid varje skanning för fotbollsprops (halv -> full insats) och sides/totals (data -> LIVE med notiser, insats 1–10u efter styrkan). Vänder CLV till negativt över minst 30 spel går marknaden tillbaka till försiktigt läge. |
| Marknader som spelas | shots_on_target | Övriga marknader används bara för att mäta Kambis marginal. |
| Edgekrav per marknad (före gemensamt krav) | shots 2 %, shots_on_target 2 %, goal 4 %, assist 4 % | Gemensamma kravet 6 % gäller ovanpå. |
| Utan Pinnacle/tvåsidig källa | +3 % edge, minst 3 källor |  |
| Försiktig skottmarginal | k ≥ 1.2 | Edgen måste hålla även med en försiktig marginal, annars skuggspel. |
| Kambi mot Pinnacle (målförväntan) | max 10 % skillnad | Annars hoppas matchen över (olika regler, gamla linjer). |
| Spelarmodell | test, vikt 0.1 | ESPN-statistik. I läget test bokförs modellens spel separat (Modelltest). |
| Spelarmodell per 90 (fb2) | skugga, 15 lagmatcher, högst 150 ESPN-utdrag kompletteras per körning | Takt per 90 (minuter ur ESPN:s bytesminut) krympt mot ligans positionssnitt (450 min skott, 630 SOT) × E[min / start]. Bokförs som p_fb2 i benloggen bredvid p_hyb och jämförs mot utfall och marknad; styr inga spel. Backtest 548 matcher: −0,015 till −0,020 i log-loss mot dagens modell (BACKTEST_PER90_2026-11-26.md). |
| Spelarmodell per 90 + kontext (fb2k) | skugga, motståndare^e × hemma/borta, vilodagar används inte | Motståndarens medgivna skott/SOT (8 matcher, krympt mot ligasnittet, 0,8–1,25) med elasticitet skott 0,75, SOT 0,5, hemma ×(1+h), borta ÷(1+h) med h skott 0,1, SOT 0,15. Bokförs som p_fb2k bredvid p_fb2; styr inga spel. Backtest: −0,003 till −0,006 i log-loss ovanpå per 90, men Pinnacles väntade mål fångar delvis samma sak. |
| Benlogg (alla ben) | på, testläge | Varje fotbollsben med modell och BEKRÄFTAD startspelare loggas före avspark (bokforing_ben_alla.json, ögonblicksbild som uppdateras fram till avspark), rättas mot ESPN och flyttas kompakt till benlogg_avgjorda.json. Underlag för att mäta modell, marknad och konsensus mot verkligheten. Första bilden (odds0, p vid första bekräftade elva) sparas separat från sista bilden före avspark, så att pappersspel (platt insats, regel "p·odds0 − 1 ≥ 0/2/5 %", odds 1,40–6,00) ger ROI och CLV per källa utan att några riktiga spel görs. Inga spel, inga notiser. |
| Modellens nivå: ankare | marknad (`model_level`: "marknad"), utfallsankrad nivå loggas bredvid | Dagens nivå dras mot marknaden (median av modell minus marknad). Nivån ankrad mot UTFALL (`modell_utfallskal.json`, logit(p') = a + b·logit(p)) loggas alltid som p_mod_utfall. Startvärden från FotMob-backtesten 26/11 (754 matcher, 6 346 startande, BACKTEST_SPELARMODELL_2026-11-26.md); egna avgjorda ben tar över per marknad/linje vid minst 150 och när kalibreringen slår rå p på de nyaste 30 %. Sätt `model_level` till "utfall" först när utfallsankringen visat sig bättre (CLV + ROI, ≥ 150 avgjorda). |
| Konsensus: marginal för ensidiga priser | 7 % tills ≥ 150 avgjorda, sedan anpassad (`consensus_margin_auto`) | Antagen marginal på ensidiga priser (propline_one_sided_margin). Anpassas mot utfall (log-loss, prövad på nyaste 30 %) i konsensus_marginal.json och används då i konsensusspåret (bara testbokföring). 51 avgjorda ben 26/11 pekade på att 7 % är för lågt (konsensus-p 43,6 % mot utfall 37,3 %). |
| Kambi-nivå mot utfall | på, kräver ≥ 150 ben och ≥ 40 matcher per marknad/linje | Kambis rättvisa sannolikhet (p_adj) kalibreras mot utfall i benloggen: logit p' = a + b·logit p_adj, prior mot ingen ändring värd 300 ben. Sparas bara om den slår rå p_adj på de nyaste 30 % av matcherna. 26/11: p_adj 30 % mot utfall 22 % på 262 ben i 15 matcher; ESPN och Opta räknar skott på mål identiskt (1 369 av 1 371 spelare), så avvikelsen ligger i marknadsnivån. Påverkar edgen för fotbollens spelarprops när en anpassning finns. |
| CLV-signal | edge ≥ 1 %, förväntad CLV ≥ 2, Pinnacle ≥ +1.5 | Släpper igenom ben som bara stoppades av edgekravet när Pinnacle rör sig åt vårt håll. |
| Max odds-ålder | 180 s |  |
| Max avvikelse från konsensus | 18 % |  |
| Ligor | 35 st | England / Premier League, England / The Championship, England / Championship, Spain / La Liga, Spain / LaLiga, Germany / Bundesliga, Germany / 2. Bundesliga, Italy / Serie A, Italy / Serie B, France / Ligue 1, France / Ligue 2, Netherlands / Eredivisie, Portugal / Liga Portugal, Portugal / Primeira Liga, Belgium / Pro League, Belgium / Jupiler, Scotland / Premiership, Turkey / Süper Lig, Turkey / Super Lig, Denmark / Superliga, Norway / Eliteserien, Sweden / Allsvenskan, Austria / Bundesliga, Switzerland / Super League, Greece / Super League, USA / MLS, Brazil / Serie A, Argentina / Liga Profesional, Champions League, Europa League, Conference League, Australia / A-League, Brazil / Brasileirao, Brazil / Copa do Brasil, Mexico / Liga MX |
| Fouls (test) | på, minst 5 % edge | Egen modell (ESPN), domarfaktor ±15 %. Bara datainsamling. |
| Sides/totals: status | datainsamling (inga notiser) | 1X2, mål över/under och asiatiskt handikapp hos Kambi mot Pinnacle utan marginal (start 5/11). LIVE slås på när ca 50 spel visar att vi slår Pinnacles stängning. |
| Sides/totals: marknader | 1x2, total, ah, corners, cah, corners_home, corners_away | 1X2, mål över/under och asiatiskt handikapp – halvlinjer (x,5) och asiatiska linjer: hela (push = insatsen tillbaka) och kvarts (halva insatsen på var närliggande linje). 90 minuter + tillägg. |
| Startelvor (props) | krävs | Används när den finns: har ESPN matchen är props spelbara först när båda elvorna är kända (ca 1 h före avspark, senast 55 min före) och spelaren måste starta. Saknar ESPN matchen (mindre ligor) bortser vi från startelvan. |
| Startelvor (sides/totals) | väntar inte | Av sedan 7/11: Pinnacle prisar redan in laguppställningar och nyheter. Spärren stoppade 138 skuggspel som slog Pinnacles stängning med +2 pe i snitt. Startelvan syns ändå i loggen och sharp money-spärren gäller. |
| Skarpa referenser (sides) | Pinnacle + Smarkets (börs) | Smarkets öppna API: köp/sälj-mitten när spreaden är högst 4 pe. Finns båda är facit snittet och Smarkets måste också visa värde. Hörnor – total, lagtotal och handikapp (Kambis 3-vägs = tvåvägs halvlinjer) – jämförs bara mot Smarkets (Pinnacle saknar dem), mot det försiktiga priset (mitten minus halva spreaden) och med +1 % extra edge; ett hörnspel och ett målspel per match; rättas mot ESPN:s matchprotokoll. Spelarprops, fouls och målskytt hos Smarkets saknar likviditet – används inte. |
| Sides/totals: edgekrav | 3 % (alternativ Pinnacle-linje +1 %) | Lägre än 5 % eftersom referensen är Pinnacles huvudlinje (skarpast i världen): mot den är 3 % en verklig edge. 1 %–3 % bokförs som Sides-skugga för att mäta nivån. |
| Sides/totals: högsta edge | 15 % | Större edge mot Pinnacle = nästan alltid gammal linje, nyhet (uppställning/skada) eller fel match. Bokförs som skugga. |
| Sides/totals: oddsram | 1,25–10,00 | Bredare än props uppåt så att oavgjort och små skrällar kommer med. |
| Sides/totals: Pinnacles insatsgräns | minst 500; under 2000 krävs +1 % edge | Gränsen visar hur skarp Pinnacles linje är. Låg gräns (ofta lägre divisioner) = svagare referens -> högre krav. |
| Sides/totals: mindre ligor | på – alla Kambi-ligor (ej esport) inom 12 h före avspark, max 150 matcher | Lägre divisioner och mindre ligor har oftare felsatta linjer. Bara huvudmarknaderna hämtas (snabbt). Rättas mot ESPN:s samlade resultattavla. |
| Sides/totals: övrigt | max oddsfall 3 %, sharp money mot oss 2 pe, ett spel per match, inom 24 h före avspark, insats 1–10u efter styrkan (max 10u) | Samma spärrar som övriga sporter. Rättas mot ESPN:s slutresultat. |
| Sides/totals: rättning | ESPN, FotMob, LiveScore, goal-api, API-Football (av: ingen nyckel); void efter 48 h vid uppskjuten/inställd/avbruten match | Ser en källa att matchen är uppskjuten, inställd eller avbruten och den inte spelats inom 48 h från avspark blir spelet struket (void, insatsen tillbaka). Matcher som ingen källa täcker rättas för hand i rattning_manuell.json (repot). |
| OddsPapi / bet365 (spelarprops, referens) | datainsamling, ingen röst (`oddspapi_voice` false) | Pinnacle saknar spelarprops, bet365 är jämförelsen. Bulk: ett anrop per 5 ligor (`odds-by-tournaments`, bookmakers=bet365), aldrig match för match. Budget 250 anrop/månad: månadsstopp 230 (`oddspapi_month_stop`), anropen läggs strax före avspark: en ligagrupp hämtas när den har en match som startar inom 6 h (`oddspapi_window_h`) och senaste hämtningen är äldre än 150 min (`oddspapi_ttl_min`); grupper utan match nära avspark hoppas över och deras spelschema förnyas högst var 24:e timme (`oddspapi_schedule_ttl_h`). Fönstret är en startgissning (bet365 öppnar spelarprops sent) som justeras efter när priserna faktiskt dyker upp. Ligor: `oddspapi_tournaments` (PL 17, La Liga 8, Serie A 23, Bundesliga 35, Ligue 1 34, Champions League 7 (ej verifierad), Conference League 34480). Skott och skott på mål, linje N,5 = över, ensidigt. OddsPapis periodetikett är opålitlig och filtrerar inget; sparas i oddspapi_bet365.json. Rösten slås på först när jämförelsen mot PropLine (minst ~150 avgjorda, CLV + ROI) visar att den stämmer. Nyckel: ODDS_PAPI_KEY. |

## NBA

| Parameter | Värde | Förklaring |
|---|---|---|
| Status | LIVE (notiser) |  |
| LIVE: edgekrav per marknad | points 7 %, threes 7 %, assists 7 %, rebounds 7 %, steals 7 %, blocks 7 %, pr 7 %, pra 7 %, ra 7 %, pa 7 % | Marknader som saknas här (steals, blocks, PRA …) spelas inte live. |
| LIVE: högsta edge | 20 % | Större edge slog inte stängningen i datan (oftast fel i linje/modell). |
| LIVE: modellen | får inte säga emot (modellens edge ≥ 5 % om den har en rad); krävs för  | 12/11, 1 378 spel: assist/returer/trepoängare utan modellrad slog stängningen med +2,8 pe (t 11,6); poäng över utan modellens stöd gav −18 %. Spel med modellens stöd väljs först. |
| LIVE: jämförelsekällor | minst 2, varav Pinnacle | Pinnacle, Kalshi, DraftKings (via ESPN), SportsGameOdds, The Odds API |
| LIVE: oddsram | 1,60–3,50 |  |
| LIVE: risk | max 10u/spel i LIVE-bokföringen; inga tak per match eller dag | Taken togs bort 18/11 (du väljer själv). Insatsen du spelar är nivåernas flat 1–3u. |
| Modellen: vikt i blandningen | 0.075 × dq (halveras vid stor avvikelse) | Logit-blandning modell/marknad i modelltestets analys och skuggfälten (p_blend, p_faktorer, p_betyg). Sänkt från 0,3 den 26/11: stängningen rör sig 7,5 % av vägen mot modellen och walk-forward på 5 374 ben valde 0,075–0,1; 0,3 var sämre än marknaden på points, pra och assists (KVANTRAPPORT_NBA_2026-11-26.md). Vad modelltestet bokar avgörs av kalibreringen nedan. |
| Modellen: kalibrering | automatisk, per marknad, prövad framåt | Alla ben modellen räknar på loggas och rättas (inte bara de som bokas). Varje körning prövas tre varianter på de nyaste avgjorda benen: marknaden, kalibrerad marknad och marknad + modellens avvikelser. Modellen får vikt bara om den slår marknaden spel för spel (t ≥ 2, minst 150 testben); vikten krymps då efter hur överkonfident den är. Modelltestet bokar bara på marknader där modellen har förtjänat vikt (20/11: 1 143 spel visade ingen vikt). |
| Skuggspel | edge ≥ 4 % som stoppats av en regel | Golvet höjdes från 2 % till 4 % (20/11): 1 036 skuggspel på 2–4 % gav ROI +0,3 % och CLV +0,4. Marknadens och modellens träffsäkerhet följs i kalibreringsloggen, som har alla ben. |
| Brier modell / marknad | visas under Resultat | Mäter om modellen slår marknadens egen sannolikhet på avgjorda spel (lägre = bättre). |
| Matcher | inom 30 h, max 15 |  |
| US-bolag via The Odds API | 40–240 min före start | Andel av krediterna: 60 %. |
| Sides/totals | på – moneyline, spread, totala poäng mot Pinnacle | Hela matchen inkl. förlängning. Pinnacle utan marginal är facit; samma regler som fotbollens sides (insatsgräns, alternativ linje +1 % edge, oddsfall, sharp money, ett spel per match). Inga extra anrop: priserna finns i props-svaren. |
| Sides/totals: edge | 3 %–15 % | Under = skuggspel (från 1 %). Över = nästan alltid gammal linje eller nyhet. |
| Sides/totals: oddsram | 1,40–6,50 | Nivåerna (A/B/C) har sina egna oddsramar ovanpå. |
| Sides/totals: utklassning | över på totalen stoppas vid risk > 40 % | P(/marginal/ > 15) ur Pinnacles spread (marginal ~ Normal(spread, 12,5)). 40 % ≈ spread 11,5: tempot går ner och startarna sätter sig. |


## Formmotorn (formengine/) - nya parametrar

Dessa styr enbart den nya motorn (se docs/PLAN.md), inte den gamla CLV-baserade
kedjan ovan. Läses via `formengine/staking/config.py:load_staking_config()`.

| Parameter (settings.json) | Värde | Förklaring |
|---|---|---|
| `formengine_kelly_fraction` | 0.15 | Hur stor andel av fullt Kelly som faktiskt satsas (låg fractional Kelly, 0,10x–0,25x rekommenderat). |
| `formengine_max_stake_fraction_per_parlay` | 0.02 | Hårt tak per enskild parlay, andel av bankroll. Gäller oavsett vad Kelly-formeln ger. |
| `formengine_max_daily_exposure_fraction` | 0.06 | Hårt tak för total insats över alla parlayer samma dag. Överskott skalas ner proportionellt. |
| `formengine_shadow_ntfy_topic` | "" (tom) | ntfy-topic för shadow-notiser ([SHADOW]-märkta, se `.github/workflows/formengine_shadow.yml`). Tom = notiserna loggas bara i workflow-outputen, ingen push skickas. Sätt till en egen topic och prenumerera i ntfy-appen för att se shadow-parlayer live - använd INTE den skarpa `ntfy_topic`. |
