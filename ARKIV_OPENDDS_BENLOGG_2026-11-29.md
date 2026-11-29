# Arkiv: bet365-referens (OddsPapi), backtest och benlogg (26–29/11/2026)

Projektet avbröts 29/11 av användaren. Inget är borttaget; det här är en notis om vad som byggdes, var det ligger och hur man stänger av det.

## Vad som byggdes (alla PR:er mergade till `main`)
- **OddsPapi** (`propsbot/sources/oddspapi.py`, #35/#36): bulk-hämtning av bet365:s spelarprops (5 ligor per anrop, månadsstopp 230 av 250). Bara datainsamling till `oddspapi_bet365.json`; ingen röst i konsensusen (`oddspapi_voice` false). Avstängning: `oddspapi_enabled: false` i `settings.json`.
- **Backtest** (`tools/backtest_fotmob.py`, manuell workflow `backtest_fotmob.yml`, analys i `BACKTEST_SPELARMODELL_2026-11-26.md`): dagens modell mot minut-/xG-/motståndarvarianter på 754 FotMob-matcher.
- **Benlogg** (`propsbot/benlogg.py`, #37/#38/#43/#45): loggar alla ben med bekräftad startspelare (`bokforing_ben_alla.json`, `benlogg_avgjorda.json`), pappersspel (ROI/CLV), marginal per linje och oddsnivå, nivåkalibrering mot utfall (`modell_utfallskal.json`), konsensusmarginal. Ingen separat avstängning; anropas från `spelarprops.record_hyb`.
- Den andra sessionens Kambi-nivå (`kambi_nivakal.json`, `kambi_level_cal`) bygger på benloggen och är live i huvudspåret; av med `kambi_level_cal: false`.

## Slutläge (29/11 08:00 UTC, 1 237 avgjorda ben, 53 matcher, bara skott på mål)
- Pappersspel: alla ben ROI −37 %, alla filtrerade regler −20 till −41 % (t −2 till −3,5), CLV ≈ 0.
- Brier linje 0,5: marknad 0,1810, modell 0,1902, konsensus 0,1903. Linje 1,5 och 2,5+: i princip lika.
- Marknadens "rättvisa" p ligger 5–7 pp över utfallet. Lägst marginal på odds 1,6–1,9 (ROI −9 %, t −1,1).
- Slutsats: ingen edge på skott på mål mot Unibet i det som mättes.

## Förbehåll
- Benen i samma match är korrelerade: den effektiva stickprovsstorleken ligger närmare antalet matcher (53) än antalet ben (1 237). t-värdena ovan är inte klustrade och överdriver signifikansen.
- Siffrorna bygger på de p-värden som loggades då (äldre modellvarianter). Modellen byggdes om efter 28/11 av andra sessioner och är inte mätt här.
- Pappersspelen räknar mot odds vid första bekräftade elva; CLV mot sista bild före avspark, inte exakt stängning.

## Opåverkat
Inga trösklar, insatser eller spelbeslut ändrades av det här arbetet. De bokade läsningarna för projektet var engångsläsningar och är förbrukade.
