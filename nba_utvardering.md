# NBA – utvärdering på framåtriktad data (2026-12-06T23:29:42+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 70 | 70 | 60 | 29 | 68 | -4.9 % | -5.1 % | 6.6 | 3.12 (+2.48…+3.81) | 3.06 | 0.93 | +85.3 % | 2.16 | – |
| spel | 692 | 692 | 235 | 35 | 652 | +6.5 % | +5.4 % | 14.5 | 2.31 (+1.99…+2.66) | 2.26 | 0.84 | +77.4 % | 2.34 | – |
| skugga | 2099 | 2099 | 253 | 35 | 1962 | +3.0 % | +3.2 % | 39.8 | 1.01 (+0.82…+1.21) | 0.85 | 0.82 | +67.8 % | 1.71 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.35…+0.38) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 468 | 1.34 (+0.75…+1.68) | +72.1 % | +1.1 % |
| blocks | **ok** | 32 | 4.31 (+2.95…+5.53) | +96.9 % | +18.5 % |
| pa | **osäker** | 76 | 0.78 (-0.56…+1.33) | +65.3 % | +3.9 % |
| points | **ok** | 942 | 1.35 (+0.80…+1.46) | +68.8 % | +2.0 % |
| pr | **ok** | 140 | 1.68 (+0.87…+2.26) | +75.5 % | +7.8 % |
| pra | **ok** | 56 | 1.15 (+0.42…+2.31) | +70.9 % | -28.2 % |
| ra | **osäker** | 177 | 0.69 (-0.28…+1.06) | +64.7 % | +10.1 % |
| rebounds | **ok** | 560 | 0.98 (+0.70…+1.27) | +70.2 % | -3.0 % |
| steals | **ok** | 82 | 5.39 (+4.09…+8.16) | +93.9 % | +38.2 % |
| threes | **ok** | 328 | 1.22 (+0.59…+1.64) | +67.0 % | +13.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 43 | 3.06 | -0.0 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 284 | 2.59 | +11.7 % |
| spel | borttagen | 81 | 2.74 | -13.8 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 845 | 0.65 | +4.4 % |
| skugga | borttagen | 277 | 1.40 | -3.9 % |
| skugga | flyttad linje (för oss) | 250 | 4.91 | +15.6 % |
| skugga | flyttad linje (mot oss) | 58 | -4.49 | -12.3 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 232 | -0.03 | -3.0 % |
| modelltest | borttagen | 146 | 0.30 | +0.5 % |
| modelltest | flyttad linje (för oss) | 112 | 4.43 | +13.5 % |
| modelltest | flyttad linje (mot oss) | 50 | -6.18 | -24.9 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0373…+0.0462 | 1.05 (+0.24…+1.90) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0931 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0108…+0.0482 | -0.46 (-0.90…+0.14) | 14 | -3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0423…+0.0792 | -0.23 (-1.99…+1.29) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0034…+0.1247 | -0.08 (-0.94…+0.85) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0435…+0.0581 | 0.10 (-0.89…+0.94) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0007…+0.0670 | -0.33 (-0.77…+0.11) | 19 | -14.2 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0228…+0.1289 | 3.50 (+1.58…+5.07) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0114…+0.0646 | 0.11 (-0.70…+1.28) | 12 | +30.1 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.499, assists 0.619, threes 0.910, pra 0.972, points 0.974, rebounds 0.982, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0014…+0.0020 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0226…+0.0621 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0045 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0119…+0.0527 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0060 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0154…+0.0722 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 31 | +19.3 % | 3.45 |
| 2.00–2.50 | 33 | -23.8 % | 2.84 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
