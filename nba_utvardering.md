# NBA – utvärdering på framåtriktad data (2026-12-27T03:21:18+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 29 | 29 | 25 | 9 | 28 | +12.6 % | +16.1 % | 5.0 | 4.05 (+2.37…+5.26) | 4.35 | 0.76 | +86.2 % | 2.76 | – |
| spel | 228 | 228 | 78 | 12 | 223 | +3.9 % | +3.8 % | 15.4 | 2.68 (+2.31…+3.11) | 2.53 | 0.88 | +75.0 % | 1.48 | – |
| skugga | 753 | 753 | 92 | 12 | 706 | -2.1 % | -1.1 % | 33.1 | 1.47 (+1.19…+1.78) | 1.33 | 0.81 | +71.4 % | 1.94 | – |
| modelltest | 124 | 124 | 25 | 4 | 105 | -8.1 % | -8.9 % | 12.1 | -1.08 (-1.63…-0.69) | -0.89 | 0.78 | +34.2 % | 0.79 | 0.3022 / 0.2545 (105) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 166 | 1.22 (+0.33…+1.32) | +63.3 % | -12.2 % |
| blocks | **ok** | 65 | 5.29 (+4.62…+6.58) | +95.4 % | +20.4 % |
| pa | **osäker** | 51 | 1.63 (-0.33…+1.83) | +72.5 % | +14.0 % |
| points | **ok** | 199 | 1.90 (+1.33…+2.50) | +78.2 % | -0.3 % |
| pr | **ok** | 70 | 1.74 (+0.24…+2.32) | +75.4 % | -8.8 % |
| pra | **ok** | 26 | 1.53 (+0.59…+2.30) | +64.0 % | +3.5 % |
| ra | **ok** | 81 | 1.19 (+0.98…+1.77) | +75.0 % | -9.3 % |
| rebounds | **ok** | 153 | 1.09 (+0.32…+1.77) | +72.8 % | -5.7 % |
| steals | **ok** | 80 | 4.19 (+2.96…+4.97) | +90.0 % | -2.0 % |
| threes | **osäker** | 119 | 0.58 (-0.23…+1.62) | +51.3 % | +17.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 22 | 4.35 | +8.5 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 198 | 2.51 | +7.5 % |
| spel | borttagen | 26 | 4.06 | -32.5 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 564 | 1.18 | -2.5 % |
| skugga | borttagen | 117 | 1.97 | -0.5 % |
| skugga | flyttad linje (för oss) | 52 | 5.90 | -4.7 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 91 | -0.75 | +2.1 % |
| modelltest | borttagen | 24 | -1.28 | -50.6 % |
| modelltest | flyttad linje (för oss) | 2 | 0.07 | +83.0 % |
| modelltest | flyttad linje (mot oss) | 3 | -10.33 | -100.0 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2652 / 0.2575 (3) | – | 2.57 (–) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 3 | -30.0 % |
| pra | **shadow** | 0.3252 / 0.2564 (37) | – | -1.56 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 6 | +42.8 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 1 marknader: pra 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 105 | 0.2530 | 0.2545 | 0.3022 | -0.0039…-0.0004 |
| p_modell_min | 105 | 0.3093 | 0.2545 | 0.3022 | +0.0334…+0.0746 |
| p_faktorer | 105 | 0.2550 | 0.2545 | 0.3022 | -0.0005…+0.0011 |
| p_faktorer_ra | 105 | 0.2952 | 0.2545 | 0.3022 | +0.0128…+0.0499 |
| p_betyg | 105 | 0.2552 | 0.2545 | 0.3022 | +0.0002…+0.0011 |
| p_betyg_ra | 105 | 0.2932 | 0.2545 | 0.3022 | +0.0277…+0.0543 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 14 | -1.6 % | 5.12 |
| 2.00–2.50 | 12 | +26.2 % | 2.92 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
