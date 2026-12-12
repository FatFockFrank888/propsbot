# NBA – utvärdering på framåtriktad data (2026-12-12T21:50:43+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 76 | 76 | 63 | 32 | 76 | +1.3 % | +2.7 % | 6.8 | 3.03 (+2.35…+3.74) | 2.98 | 0.92 | +85.5 % | 2.24 | – |
| spel | 751 | 751 | 260 | 40 | 715 | +7.0 % | +6.0 % | 14.5 | 2.34 (+2.05…+2.65) | 2.29 | 0.85 | +77.4 % | 2.41 | – |
| skugga | 2285 | 2285 | 281 | 40 | 2149 | +2.7 % | +2.8 % | 39.8 | 1.05 (+0.85…+1.29) | 0.87 | 0.82 | +68.2 % | 1.73 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.37…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 513 | 1.36 (+0.79…+1.65) | +71.3 % | +3.7 % |
| blocks | **ok** | 37 | 4.92 (+3.28…+6.66) | +97.3 % | +15.8 % |
| pa | **osäker** | 90 | 0.87 (-0.58…+1.12) | +64.8 % | +10.6 % |
| points | **ok** | 1002 | 1.38 (+0.80…+1.45) | +69.5 % | +1.8 % |
| pr | **ok** | 155 | 1.59 (+0.73…+2.07) | +73.9 % | +4.3 % |
| pra | **ok** | 68 | 1.40 (+0.71…+2.72) | +72.3 % | -28.5 % |
| ra | **osäker** | 189 | 0.92 (-0.08…+1.28) | +67.2 % | +8.8 % |
| rebounds | **ok** | 603 | 1.03 (+0.73…+1.34) | +70.4 % | -3.0 % |
| steals | **ok** | 100 | 5.08 (+3.94…+7.32) | +94.9 % | +36.6 % |
| threes | **ok** | 355 | 1.13 (+0.54…+1.51) | +66.7 % | +11.2 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 50 | 2.95 | +6.4 % |
| live | borttagen | 6 | 3.69 | -33.2 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 338 | 2.60 | +12.7 % |
| spel | borttagen | 85 | 2.79 | -15.8 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 967 | 0.70 | +3.8 % |
| skugga | borttagen | 305 | 1.48 | -4.3 % |
| skugga | flyttad linje (för oss) | 258 | 5.02 | +16.2 % |
| skugga | flyttad linje (mot oss) | 61 | -4.31 | -13.3 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 232 | -0.03 | -3.0 % |
| modelltest | borttagen | 146 | 0.30 | +0.5 % |
| modelltest | flyttad linje (för oss) | 112 | 4.43 | +13.5 % |
| modelltest | flyttad linje (mot oss) | 50 | -6.18 | -24.9 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0394…+0.0508 | 1.05 (+0.23…+1.88) | 17 | -20.4 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0091…+0.0483 | -0.46 (-0.87…+0.16) | 15 | +3.6 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0438…+0.0803 | -0.23 (-1.82…+1.29) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0040…+0.1230 | -0.08 (-0.92…+0.92) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0403…+0.0563 | 0.10 (-0.95…+0.97) | 5 | +63.6 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0014…+0.0682 | -0.33 (-0.77…+0.10) | 20 | -8.0 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0132…+0.1252 | 3.50 (+1.64…+5.07) | 1 | -100.0 % |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0133…+0.0653 | 0.11 (-0.69…+1.23) | 14 | +24.0 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.468, assists 0.633, threes 0.924, points 0.967, pra 0.971, rebounds 0.984, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0229…+0.0618 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0047 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0111…+0.0512 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0029…+0.0058 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0162…+0.0724 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 33 | +17.4 % | 3.42 |
| 2.00–2.50 | 39 | -8.4 % | 2.73 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
