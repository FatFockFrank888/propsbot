# NBA – utvärdering på framåtriktad data (2026-12-22T00:23:06+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 20 | 20 | 16 | 7 | 18 | +7.7 % | +18.7 % | 5.0 | 3.89 (+1.58…+5.46) | 4.26 | 0.68 | +78.9 % | 2.21 | – |
| spel | 138 | 138 | 49 | 8 | 120 | +15.2 % | +18.4 % | 7.2 | 2.74 (+2.41…+3.26) | 2.66 | 0.87 | +76.9 % | 1.54 | – |
| skugga | 475 | 475 | 61 | 8 | 399 | +1.0 % | +1.9 % | 13.7 | 1.34 (+1.02…+1.83) | 1.28 | 0.82 | +71.1 % | 1.83 | – |
| modelltest | 68 | 68 | 13 | 2 | 66 | -6.8 % | -7.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 107 | 1.55 (+0.75…+1.78) | +69.0 % | +2.9 % |
| blocks | **ok** | 40 | 5.62 (+4.58…+6.98) | +94.7 % | +25.5 % |
| pa | **osäker** | 29 | 1.46 (-0.60…+1.87) | +70.8 % | +20.6 % |
| points | **ok** | 131 | 1.72 (+1.14…+3.10) | +79.7 % | +2.5 % |
| pr | **osäker** | 37 | 1.39 (-0.70…+2.63) | +67.6 % | -3.1 % |
| pra | **osäker** | 17 | 1.53 (-0.08…+2.34) | +62.5 % | -18.6 % |
| ra | **ok** | 54 | 0.96 (+0.74…+1.96) | +72.9 % | -18.8 % |
| rebounds | **osäker** | 94 | 0.88 (-0.30…+1.49) | +73.2 % | -0.5 % |
| steals | **ok** | 51 | 3.62 (+2.51…+4.03) | +83.3 % | +11.0 % |
| threes | **osäker** | 73 | 0.42 (-0.06…+1.39) | +50.7 % | +18.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 13 | 4.26 | -9.8 % |
| live | borttagen | 6 | 3.09 | +53.2 % |
| spel | ? | 111 | 2.63 | +16.9 % |
| spel | borttagen | 16 | 4.39 | -4.2 % |
| spel | flyttad linje (för oss) | 1 | 11.54 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 330 | 1.16 | +3.3 % |
| skugga | borttagen | 66 | 2.06 | +1.8 % |
| skugga | flyttad linje (för oss) | 28 | 5.19 | -30.0 % |
| skugga | flyttad linje (mot oss) | 9 | -9.32 | +4.6 % |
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
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 5 | -31.0 % |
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
| 1.60–2.00 | 9 | -5.1 % | 5.24 |
| 2.00–2.50 | 9 | +20.6 % | 2.68 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
