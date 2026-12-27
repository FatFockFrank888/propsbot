# NBA – utvärdering på framåtriktad data (2026-12-27T21:43:21+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 31 | 31 | 27 | 10 | 28 | +12.6 % | +16.1 % | 5.0 | 4.05 (+2.39…+5.21) | 4.33 | 0.77 | +86.7 % | 2.72 | – |
| spel | 240 | 240 | 84 | 13 | 224 | +3.4 % | +3.3 % | 15.4 | 2.71 (+2.35…+3.13) | 2.57 | 0.88 | +75.1 % | 1.54 | – |
| skugga | 820 | 820 | 104 | 13 | 732 | -2.4 % | -1.6 % | 37.7 | 1.49 (+1.22…+1.81) | 1.35 | 0.82 | +71.9 % | 1.96 | – |
| modelltest | 126 | 126 | 27 | 5 | 120 | -2.3 % | -2.7 % | 12.1 | -1.04 (-1.51…-0.60) | -0.82 | 0.77 | +34.4 % | 0.80 | 0.2882 / 0.2530 (120) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 180 | 1.24 (+0.38…+1.36) | +62.9 % | -12.2 % |
| blocks | **ok** | 66 | 5.28 (+4.63…+6.49) | +95.5 % | +18.5 % |
| pa | **osäker** | 53 | 1.63 (-0.29…+1.85) | +72.5 % | +9.0 % |
| points | **ok** | 214 | 1.90 (+1.33…+2.47) | +78.3 % | -2.1 % |
| pr | **ok** | 82 | 1.88 (+0.59…+2.51) | +76.4 % | -7.2 % |
| pra | **ok** | 27 | 1.57 (+0.65…+2.37) | +65.4 % | +3.4 % |
| ra | **ok** | 91 | 1.21 (+1.03…+1.78) | +75.3 % | -9.2 % |
| rebounds | **ok** | 170 | 1.10 (+0.31…+1.75) | +73.7 % | -4.0 % |
| steals | **ok** | 83 | 4.22 (+3.04…+4.98) | +90.2 % | -1.1 % |
| threes | **osäker** | 125 | 0.59 (-0.23…+1.65) | +51.7 % | +16.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 23 | 4.33 | +8.5 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 203 | 2.55 | +7.5 % |
| spel | borttagen | 26 | 4.06 | -35.4 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 579 | 1.19 | -2.9 % |
| skugga | borttagen | 118 | 1.98 | -0.3 % |
| skugga | flyttad linje (för oss) | 54 | 5.86 | -4.7 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 94 | -0.68 | +5.4 % |
| modelltest | borttagen | 26 | -1.35 | -28.7 % |
| modelltest | flyttad linje (för oss) | 2 | 0.07 | +89.0 % |
| modelltest | flyttad linje (mot oss) | 3 | -10.33 | -100.0 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2652 / 0.2575 (3) | – | 3.05 (+1.44…+4.48) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 3 | -30.0 % |
| pra | **shadow** | 0.2862 / 0.2522 (52) | – | -1.54 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 6 | +42.8 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 1 marknader: pra 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 120 | 0.2527 | 0.2530 | 0.2882 | -0.0015…+0.0012 |
| p_modell_min | 120 | 0.2938 | 0.2530 | 0.2882 | +0.0054…+0.0690 |
| p_faktorer | 120 | 0.2529 | 0.2530 | 0.2882 | -0.0018…+0.0011 |
| p_faktorer_ra | 120 | 0.2813 | 0.2530 | 0.2882 | -0.0172…+0.0499 |
| p_betyg | 120 | 0.2530 | 0.2530 | 0.2882 | -0.0016…+0.0010 |
| p_betyg_ra | 120 | 0.2786 | 0.2530 | 0.2882 | -0.0071…+0.0496 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 14 | -1.6 % | 5.05 |
| 2.00–2.50 | 12 | +26.2 % | 2.92 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
