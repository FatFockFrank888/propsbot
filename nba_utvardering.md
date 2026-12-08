# NBA – utvärdering på framåtriktad data (2026-12-08T00:02:02+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 70 | 70 | 60 | 29 | 70 | -5.2 % | -5.0 % | 6.8 | 2.98 (+2.28…+3.68) | 2.91 | 0.93 | +84.3 % | 2.17 | – |
| spel | 708 | 708 | 240 | 37 | 666 | +5.7 % | +4.7 % | 14.5 | 2.30 (+1.99…+2.64) | 2.26 | 0.84 | +77.5 % | 2.34 | – |
| skugga | 2136 | 2136 | 259 | 37 | 2016 | +2.9 % | +3.2 % | 39.8 | 1.03 (+0.84…+1.24) | 0.86 | 0.82 | +68.1 % | 1.71 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.38) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 479 | 1.37 (+0.79…+1.74) | +72.4 % | +1.6 % |
| blocks | **ok** | 33 | 4.34 (+3.05…+5.54) | +97.0 % | +22.1 % |
| pa | **osäker** | 80 | 0.77 (-0.53…+1.37) | +64.5 % | +5.2 % |
| points | **ok** | 949 | 1.35 (+0.78…+1.46) | +69.0 % | +1.8 % |
| pr | **ok** | 141 | 1.68 (+0.89…+2.26) | +75.7 % | +6.1 % |
| pra | **ok** | 58 | 1.34 (+0.54…+2.67) | +71.4 % | -24.9 % |
| ra | **osäker** | 179 | 0.77 (-0.21…+1.18) | +65.5 % | +8.0 % |
| rebounds | **ok** | 573 | 0.99 (+0.71…+1.28) | +70.4 % | -3.4 % |
| steals | **ok** | 87 | 5.34 (+4.09…+7.99) | +94.1 % | +37.2 % |
| threes | **ok** | 335 | 1.16 (+0.54…+1.57) | +67.1 % | +11.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 45 | 2.85 | -0.6 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 292 | 2.57 | +10.1 % |
| spel | borttagen | 82 | 2.72 | -15.1 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 868 | 0.68 | +3.8 % |
| skugga | borttagen | 281 | 1.40 | -3.4 % |
| skugga | flyttad linje (för oss) | 253 | 4.97 | +16.4 % |
| skugga | flyttad linje (mot oss) | 59 | -4.36 | -12.3 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 232 | -0.03 | -3.0 % |
| modelltest | borttagen | 146 | 0.30 | +0.5 % |
| modelltest | flyttad linje (för oss) | 112 | 4.43 | +13.5 % |
| modelltest | flyttad linje (mot oss) | 50 | -6.18 | -24.9 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0373…+0.0462 | 1.05 (+0.24…+1.89) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0091…+0.0477 | -0.46 (-0.87…+0.11) | 14 | -3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0430…+0.0798 | -0.23 (-1.91…+1.24) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0009…+0.1246 | -0.08 (-0.95…+0.86) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0423…+0.0562 | 0.10 (-0.92…+0.96) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0017…+0.0684 | -0.33 (-0.76…+0.11) | 19 | -14.2 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0143…+0.1271 | 3.50 (+1.65…+5.11) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0116…+0.0639 | 0.11 (-0.70…+1.26) | 14 | +24.0 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.504, assists 0.620, threes 0.918, points 0.973, pra 0.974, rebounds 0.987, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0014…+0.0020 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0226…+0.0621 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0021…+0.0046 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0114…+0.0528 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0060 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0154…+0.0722 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 32 | +21.1 % | 3.38 |
| 2.00–2.50 | 34 | -26.0 % | 2.61 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
