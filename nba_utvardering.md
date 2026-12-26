# NBA – utvärdering på framåtriktad data (2026-12-26T22:13:23+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 29 | 29 | 25 | 9 | 28 | +12.6 % | +16.1 % | 5.0 | 4.05 (+2.37…+5.26) | 4.35 | 0.76 | +86.2 % | 2.76 | – |
| spel | 226 | 226 | 77 | 12 | 217 | +3.4 % | +3.1 % | 15.4 | 2.64 (+2.27…+3.02) | 2.52 | 0.88 | +74.7 % | 1.48 | – |
| skugga | 741 | 741 | 92 | 12 | 683 | -2.1 % | -1.4 % | 33.1 | 1.44 (+1.16…+1.76) | 1.31 | 0.81 | +71.1 % | 1.94 | – |
| modelltest | 121 | 121 | 25 | 4 | 98 | -7.3 % | -8.0 % | 9.3 | -1.18 (-1.78…-0.77) | -1.06 | 0.80 | +32.7 % | 0.75 | 0.3023 / 0.2548 (98) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 166 | 1.24 (+0.35…+1.36) | +63.2 % | -13.2 % |
| blocks | **ok** | 64 | 5.39 (+4.80…+6.64) | +96.8 % | +14.8 % |
| pa | **osäker** | 50 | 1.64 (-0.44…+1.87) | +72.9 % | +12.0 % |
| points | **ok** | 196 | 1.87 (+1.35…+2.55) | +77.8 % | -0.0 % |
| pr | **ok** | 68 | 1.71 (+0.07…+2.28) | +74.6 % | -8.8 % |
| pra | **ok** | 25 | 1.44 (+0.36…+2.24) | +62.5 % | +3.5 % |
| ra | **ok** | 79 | 1.23 (+1.03…+1.85) | +75.9 % | -8.1 % |
| rebounds | **ok** | 151 | 0.93 (+0.21…+1.47) | +71.5 % | -5.4 % |
| steals | **ok** | 78 | 4.13 (+2.92…+4.99) | +89.6 % | -2.0 % |
| threes | **osäker** | 119 | 0.60 (-0.22…+1.69) | +51.3 % | +21.0 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 22 | 4.35 | +8.5 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 196 | 2.50 | +7.1 % |
| spel | borttagen | 25 | 3.82 | -32.5 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 541 | 1.17 | -2.3 % |
| skugga | borttagen | 113 | 1.85 | -0.4 % |
| skugga | flyttad linje (för oss) | 50 | 5.83 | -8.1 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 81 | -0.91 | +1.4 % |
| modelltest | borttagen | 20 | -1.15 | -44.4 % |
| modelltest | flyttad linje (för oss) | 1 | -1.52 | +83.0 % |
| modelltest | flyttad linje (mot oss) | 2 | -11.92 | -100.0 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2652 / 0.2575 (3) | – | 2.57 (–) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 3 | -30.0 % |
| pra | **shadow** | 0.3309 / 0.2577 (30) | – | -2.07 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 6 | +42.8 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 1 marknader: pra 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 98 | 0.2533 | 0.2548 | 0.3023 | -0.0053…-0.0004 |
| p_modell_min | 98 | 0.3102 | 0.2548 | 0.3023 | +0.0309…+0.0777 |
| p_faktorer | 98 | 0.2554 | 0.2548 | 0.3023 | -0.0004…+0.0011 |
| p_faktorer_ra | 98 | 0.2981 | 0.2548 | 0.3023 | +0.0174…+0.0499 |
| p_betyg | 98 | 0.2555 | 0.2548 | 0.3023 | +0.0001…+0.0011 |
| p_betyg_ra | 98 | 0.2930 | 0.2548 | 0.3023 | +0.0263…+0.0564 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 14 | -1.6 % | 5.12 |
| 2.00–2.50 | 12 | +26.2 % | 2.92 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
