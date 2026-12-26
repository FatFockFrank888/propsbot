# NBA – utvärdering på framåtriktad data (2026-12-26T20:15:45+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 29 | 29 | 25 | 9 | 28 | +12.6 % | +16.1 % | 5.0 | 4.05 (+2.37…+5.26) | 4.35 | 0.76 | +86.2 % | 2.76 | – |
| spel | 226 | 226 | 77 | 12 | 215 | +4.4 % | +4.0 % | 15.4 | 2.62 (+2.25…+3.00) | 2.50 | 0.88 | +74.2 % | 1.47 | – |
| skugga | 736 | 736 | 92 | 12 | 675 | -2.6 % | -2.1 % | 33.1 | 1.45 (+1.17…+1.78) | 1.32 | 0.81 | +71.3 % | 1.97 | – |
| modelltest | 120 | 120 | 25 | 4 | 96 | -5.4 % | -6.0 % | 9.3 | -1.14 (-1.71…-0.66) | -1.04 | 0.80 | +33.3 % | 0.74 | 0.3008 / 0.2534 (96) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 166 | 1.25 (+0.36…+1.36) | +63.4 % | -11.0 % |
| blocks | **ok** | 64 | 5.42 (+4.79…+6.75) | +96.6 % | +14.8 % |
| pa | **osäker** | 49 | 1.64 (-0.34…+1.92) | +72.9 % | +12.0 % |
| points | **ok** | 196 | 1.92 (+1.38…+2.69) | +78.3 % | -1.5 % |
| pr | **ok** | 68 | 1.71 (+0.02…+2.28) | +74.6 % | -8.8 % |
| pra | **ok** | 25 | 1.44 (+0.34…+2.29) | +62.5 % | +3.5 % |
| ra | **ok** | 79 | 1.27 (+1.05…+1.94) | +76.6 % | -9.5 % |
| rebounds | **ok** | 147 | 0.91 (+0.14…+1.43) | +71.1 % | -6.6 % |
| steals | **ok** | 78 | 4.13 (+2.96…+4.99) | +89.6 % | -2.0 % |
| threes | **osäker** | 119 | 0.63 (-0.23…+1.72) | +51.3 % | +21.0 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 22 | 4.35 | +8.5 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 192 | 2.48 | +8.2 % |
| spel | borttagen | 25 | 3.82 | -32.5 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 531 | 1.18 | -2.8 % |
| skugga | borttagen | 110 | 1.87 | -0.4 % |
| skugga | flyttad linje (för oss) | 50 | 5.83 | -9.9 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 80 | -0.88 | +4.0 % |
| modelltest | borttagen | 19 | -1.07 | -44.4 % |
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
| pra | **insufficient_data** | 0.3278 / 0.2532 (28) | – | -2.01 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 6 | +42.8 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 96 | 0.2525 | 0.2534 | 0.3008 | -0.0020…+0.0000 |
| p_modell_min | 96 | 0.3092 | 0.2534 | 0.3008 | +0.0306…+0.0804 |
| p_faktorer | 96 | 0.2541 | 0.2534 | 0.3008 | -0.0001…+0.0011 |
| p_faktorer_ra | 96 | 0.2998 | 0.2534 | 0.3008 | +0.0397…+0.0530 |
| p_betyg | 96 | 0.2541 | 0.2534 | 0.3008 | +0.0001…+0.0012 |
| p_betyg_ra | 96 | 0.2918 | 0.2534 | 0.3008 | +0.0261…+0.0582 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 14 | -1.6 % | 5.12 |
| 2.00–2.50 | 12 | +26.2 % | 2.92 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
