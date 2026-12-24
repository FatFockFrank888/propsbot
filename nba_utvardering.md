# NBA – utvärdering på framåtriktad data (2026-12-24T01:21:25+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 26 | 26 | 22 | 8 | 19 | +10.8 % | +22.0 % | 5.0 | 4.29 (+2.51…+5.49) | 4.73 | 0.73 | +84.6 % | 2.72 | – |
| spel | 195 | 195 | 68 | 10 | 149 | +5.0 % | +6.5 % | 14.7 | 2.77 (+2.51…+3.14) | 2.59 | 0.87 | +76.3 % | 1.60 | – |
| skugga | 636 | 636 | 79 | 10 | 499 | +2.6 % | +3.3 % | 16.0 | 1.54 (+1.17…+2.02) | 1.40 | 0.80 | +72.2 % | 1.97 | – |
| modelltest | 68 | 68 | 13 | 2 | 66 | -6.8 % | -7.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 144 | 1.49 (+0.63…+1.51) | +65.0 % | -6.3 % |
| blocks | **ok** | 55 | 5.50 (+4.88…+6.92) | +96.4 % | +5.1 % |
| pa | **osäker** | 41 | 1.81 (-0.71…+2.84) | +71.1 % | +27.7 % |
| points | **ok** | 169 | 2.04 (+1.39…+2.77) | +80.2 % | +2.9 % |
| pr | **osäker** | 57 | 1.72 (-0.30…+2.66) | +74.1 % | +1.7 % |
| pra | **ok** | 22 | 1.41 (+0.31…+2.33) | +59.1 % | -11.6 % |
| ra | **ok** | 65 | 1.08 (+0.81…+1.76) | +75.0 % | -17.3 % |
| rebounds | **ok** | 129 | 1.07 (+0.13…+1.51) | +72.3 % | +4.3 % |
| steals | **ok** | 74 | 4.11 (+2.87…+5.04) | +89.0 % | +10.6 % |
| threes | **osäker** | 101 | 0.41 (-0.03…+1.12) | +53.7 % | +22.4 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 19 | 4.73 | -4.4 % |
| live | borttagen | 7 | 3.11 | +53.2 % |
| spel | ? | 163 | 2.57 | +7.4 % |
| spel | borttagen | 23 | 4.29 | -19.2 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 457 | 1.24 | +3.8 % |
| skugga | borttagen | 99 | 1.98 | +3.4 % |
| skugga | flyttad linje (för oss) | 44 | 6.10 | -17.1 % |
| skugga | flyttad linje (mot oss) | 11 | -7.92 | +16.1 % |
| modelltest | ? | 55 | -0.95 | -0.8 % |
| modelltest | borttagen | 13 | -0.43 | -37.1 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 3 | +90.3 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 2 | +5.0 % |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 2 | -100.0 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 6 | -14.8 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 4 | +10.0 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 66 | 0.2529 | 0.2533 | 0.2905 | – |
| p_modell_min | 66 | 0.2980 | 0.2533 | 0.2905 | – |
| p_faktorer | 66 | 0.2538 | 0.2533 | 0.2905 | – |
| p_faktorer_ra | 66 | 0.2997 | 0.2533 | 0.2905 | – |
| p_betyg | 66 | 0.2538 | 0.2533 | 0.2905 | – |
| p_betyg_ra | 66 | 0.2827 | 0.2533 | 0.2905 | – |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 10 | +2.0 % | 5.46 |
| 2.00–2.50 | 9 | +20.6 % | 2.98 |
| 2.50–3.00 | 0 | – | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
