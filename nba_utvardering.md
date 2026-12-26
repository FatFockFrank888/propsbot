# NBA – utvärdering på framåtriktad data (2026-12-26T02:40:04+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 29 | 29 | 25 | 9 | 26 | +13.9 % | +17.4 % | 5.0 | 4.17 (+2.49…+5.33) | 4.52 | 0.75 | +85.7 % | 2.66 | – |
| spel | 219 | 219 | 74 | 11 | 206 | +2.1 % | +2.2 % | 15.4 | 2.67 (+2.34…+3.02) | 2.54 | 0.87 | +74.0 % | 1.48 | – |
| skugga | 695 | 695 | 84 | 11 | 655 | -1.8 % | -1.1 % | 27.3 | 1.45 (+1.15…+1.77) | 1.31 | 0.81 | +71.3 % | 1.95 | – |
| modelltest | 99 | 99 | 18 | 3 | 81 | -7.5 % | -7.5 % | 9.3 | -1.19 (-2.15…-0.69) | -1.09 | 0.80 | +33.7 % | 0.79 | 0.2991 / 0.2542 (81) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 157 | 1.29 (+0.40…+1.41) | +63.2 % | -12.5 % |
| blocks | **ok** | 59 | 5.45 (+4.85…+6.78) | +96.6 % | +11.2 % |
| pa | **osäker** | 48 | 1.62 (-0.29…+1.90) | +72.3 % | +13.2 % |
| points | **ok** | 181 | 1.90 (+1.30…+2.60) | +78.2 % | -0.3 % |
| pr | **ok** | 66 | 1.83 (+0.25…+2.60) | +76.6 % | -4.3 % |
| pra | **ok** | 24 | 1.44 (+0.37…+2.23) | +62.5 % | +3.5 % |
| ra | **ok** | 76 | 1.11 (+0.89…+1.72) | +75.7 % | -10.0 % |
| rebounds | **ok** | 140 | 0.90 (+0.12…+1.41) | +70.7 % | -6.2 % |
| steals | **ok** | 77 | 4.18 (+2.99…+5.04) | +89.5 % | -1.8 % |
| threes | **osäker** | 115 | 0.66 (-0.20…+1.76) | +50.9 % | +21.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 21 | 4.52 | +9.7 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 186 | 2.53 | +5.8 % |
| spel | borttagen | 25 | 3.82 | -32.5 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 519 | 1.19 | -1.9 % |
| skugga | borttagen | 106 | 1.92 | +0.8 % |
| skugga | flyttad linje (för oss) | 48 | 5.77 | -9.9 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 72 | -0.92 | -1.2 % |
| modelltest | borttagen | 17 | -1.08 | -42.3 % |
| modelltest | flyttad linje (för oss) | 1 | -1.52 | +83.0 % |
| modelltest | flyttad linje (mot oss) | 2 | -11.92 | -100.0 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.82 (–) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 2 | +5.0 % |
| pra | **insufficient_data** | 0.3371 / 0.2580 (15) | – | -2.33 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 5 | +33.0 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 81 | 0.2533 | 0.2542 | 0.2991 | -0.0030…+0.0000 |
| p_modell_min | 81 | 0.3042 | 0.2542 | 0.2991 | +0.0306…+0.0736 |
| p_faktorer | 81 | 0.2549 | 0.2542 | 0.2991 | -0.0001…+0.0016 |
| p_faktorer_ra | 81 | 0.2996 | 0.2542 | 0.2991 | +0.0397…+0.0530 |
| p_betyg | 81 | 0.2548 | 0.2542 | 0.2991 | +0.0001…+0.0010 |
| p_betyg_ra | 81 | 0.2870 | 0.2542 | 0.2991 | +0.0261…+0.0482 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 13 | -8.8 % | 5.46 |
| 2.00–2.50 | 11 | +37.7 % | 2.92 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
