# NBA – utvärdering på framåtriktad data (2026-12-13T02:42:07+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 77 | 77 | 64 | 33 | 76 | +1.3 % | +2.7 % | 6.8 | 2.92 (+2.23…+3.59) | 2.85 | 0.92 | +84.4 % | 2.19 | – |
| spel | 758 | 758 | 261 | 40 | 717 | +7.0 % | +5.9 % | 14.5 | 2.33 (+2.03…+2.65) | 2.28 | 0.85 | +77.5 % | 2.41 | – |
| skugga | 2291 | 2291 | 281 | 40 | 2160 | +2.6 % | +2.7 % | 39.8 | 1.06 (+0.87…+1.28) | 0.88 | 0.82 | +68.4 % | 1.74 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.38) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 515 | 1.34 (+0.78…+1.60) | +71.4 % | +3.4 % |
| blocks | **ok** | 39 | 4.96 (+3.39…+6.66) | +97.4 % | +15.8 % |
| pa | **osäker** | 90 | 0.88 (-0.46…+1.22) | +64.4 % | +10.6 % |
| points | **ok** | 1006 | 1.39 (+0.82…+1.46) | +69.7 % | +1.8 % |
| pr | **ok** | 155 | 1.59 (+0.73…+2.07) | +74.2 % | +5.0 % |
| pra | **ok** | 68 | 1.33 (+0.66…+2.60) | +70.6 % | -28.5 % |
| ra | **osäker** | 189 | 0.94 (-0.02…+1.30) | +67.6 % | +9.4 % |
| rebounds | **ok** | 603 | 1.05 (+0.76…+1.37) | +70.8 % | -3.1 % |
| steals | **ok** | 103 | 5.00 (+3.91…+7.16) | +95.1 % | +36.6 % |
| threes | **ok** | 358 | 1.09 (+0.52…+1.46) | +66.5 % | +10.7 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 51 | 2.77 | +6.4 % |
| live | borttagen | 6 | 3.69 | -33.2 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 351 | 2.57 | +12.6 % |
| spel | borttagen | 85 | 2.79 | -15.8 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1003 | 0.72 | +3.6 % |
| skugga | borttagen | 313 | 1.49 | -3.8 % |
| skugga | flyttad linje (för oss) | 264 | 4.98 | +16.2 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0390…+0.0504 | 1.05 (+0.25…+1.97) | 17 | -20.4 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0084…+0.0483 | -0.46 (-0.87…+0.15) | 15 | +3.6 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0438…+0.0802 | -0.23 (-1.80…+1.25) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0030…+0.1249 | -0.08 (-0.95…+0.90) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0402…+0.0576 | 0.10 (-0.93…+0.97) | 5 | +63.6 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0029…+0.0686 | -0.33 (-0.77…+0.08) | 20 | -8.0 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0167…+0.1247 | 3.50 (+1.81…+5.07) | 1 | -100.0 % |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0152…+0.0656 | 0.11 (-0.71…+1.22) | 14 | +24.0 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.469, assists 0.628, threes 0.929, pra 0.967, points 0.972, rebounds 0.986, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0229…+0.0620 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0047 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0111…+0.0517 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0058 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0161…+0.0722 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 33 | +17.4 % | 3.14 |
| 2.00–2.50 | 39 | -8.4 % | 2.73 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
