# NBA – utvärdering på framåtriktad data (2026-12-11T00:26:41+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 72 | 72 | 61 | 30 | 72 | -4.9 % | -4.8 % | 6.8 | 2.96 (+2.30…+3.66) | 2.90 | 0.93 | +84.7 % | 2.19 | – |
| spel | 734 | 734 | 252 | 38 | 687 | +6.4 % | +5.6 % | 14.5 | 2.31 (+2.02…+2.65) | 2.26 | 0.85 | +77.5 % | 2.41 | – |
| skugga | 2223 | 2223 | 273 | 39 | 2061 | +2.8 % | +3.0 % | 39.8 | 1.02 (+0.82…+1.23) | 0.85 | 0.82 | +68.0 % | 1.73 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.34…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 494 | 1.33 (+0.78…+1.66) | +71.0 % | +3.2 % |
| blocks | **ok** | 35 | 4.33 (+3.08…+5.52) | +97.1 % | +18.2 % |
| pa | **osäker** | 87 | 0.68 (-0.64…+1.10) | +63.9 % | +4.7 % |
| points | **ok** | 978 | 1.37 (+0.80…+1.48) | +69.4 % | +2.1 % |
| pr | **ok** | 152 | 1.57 (+0.73…+2.04) | +74.0 % | +5.1 % |
| pra | **ok** | 64 | 1.27 (+0.53…+2.71) | +70.5 % | -26.9 % |
| ra | **osäker** | 183 | 0.82 (-0.12…+1.25) | +65.9 % | +7.9 % |
| rebounds | **ok** | 592 | 1.00 (+0.72…+1.31) | +70.6 % | -2.6 % |
| steals | **ok** | 97 | 5.24 (+4.07…+7.61) | +94.7 % | +31.2 % |
| threes | **ok** | 347 | 1.16 (+0.56…+1.57) | +67.3 % | +11.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 47 | 2.84 | -0.3 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 321 | 2.56 | +11.3 % |
| spel | borttagen | 82 | 2.72 | -15.1 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 921 | 0.67 | +4.1 % |
| skugga | borttagen | 295 | 1.43 | -3.6 % |
| skugga | flyttad linje (för oss) | 255 | 4.96 | +15.4 % |
| skugga | flyttad linje (mot oss) | 60 | -4.37 | -11.8 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 232 | -0.03 | -3.0 % |
| modelltest | borttagen | 146 | 0.30 | +0.5 % |
| modelltest | flyttad linje (för oss) | 112 | 4.43 | +13.5 % |
| modelltest | flyttad linje (mot oss) | 50 | -6.18 | -24.9 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0379…+0.0486 | 1.05 (+0.21…+1.92) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0931 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0102…+0.0488 | -0.46 (-0.88…+0.14) | 14 | -3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0430…+0.0794 | -0.23 (-1.86…+1.22) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0009…+0.1246 | -0.08 (-0.95…+0.87) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0422…+0.0562 | 0.10 (-0.92…+0.96) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0003…+0.0684 | -0.33 (-0.77…+0.12) | 20 | -8.0 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0167…+0.1289 | 3.50 (+1.73…+5.04) | 1 | -100.0 % |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0115…+0.0641 | 0.11 (-0.70…+1.26) | 14 | +24.0 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.501, assists 0.612, threes 0.905, points 0.971, pra 0.974, rebounds 0.985, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0228…+0.0619 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0020…+0.0045 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0126…+0.0528 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0029…+0.0059 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0156…+0.0724 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 33 | +17.4 % | 3.42 |
| 2.00–2.50 | 35 | -22.1 % | 2.55 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
