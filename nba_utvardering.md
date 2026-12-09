# NBA – utvärdering på framåtriktad data (2026-12-09T01:22:56+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 71 | 71 | 61 | 30 | 70 | -5.2 % | -5.0 % | 6.8 | 2.98 (+2.28…+3.68) | 2.91 | 0.93 | +84.3 % | 2.17 | – |
| spel | 715 | 715 | 240 | 37 | 675 | +5.9 % | +5.0 % | 14.5 | 2.32 (+2.02…+2.67) | 2.28 | 0.84 | +77.4 % | 2.40 | – |
| skugga | 2149 | 2149 | 259 | 37 | 2040 | +2.6 % | +2.8 % | 39.8 | 1.03 (+0.84…+1.23) | 0.86 | 0.82 | +67.9 % | 1.73 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.34…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 483 | 1.34 (+0.77…+1.67) | +71.4 % | +2.1 % |
| blocks | **ok** | 34 | 4.34 (+3.11…+5.52) | +97.0 % | +22.1 % |
| pa | **osäker** | 80 | 0.67 (-0.67…+1.14) | +63.3 % | +4.8 % |
| points | **ok** | 953 | 1.37 (+0.80…+1.46) | +69.1 % | +1.7 % |
| pr | **ok** | 143 | 1.61 (+0.77…+2.14) | +74.6 % | +5.3 % |
| pra | **ok** | 60 | 1.35 (+0.59…+2.61) | +71.7 % | -27.5 % |
| ra | **osäker** | 179 | 0.80 (-0.14…+1.21) | +65.7 % | +7.9 % |
| rebounds | **ok** | 576 | 1.03 (+0.77…+1.34) | +70.7 % | -3.2 % |
| steals | **ok** | 90 | 5.33 (+4.11…+7.89) | +94.4 % | +34.2 % |
| threes | **ok** | 337 | 1.15 (+0.54…+1.53) | +67.1 % | +11.1 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 45 | 2.85 | -0.6 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 307 | 2.60 | +10.3 % |
| spel | borttagen | 82 | 2.72 | -15.1 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 891 | 0.68 | +3.5 % |
| skugga | borttagen | 287 | 1.42 | -3.9 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0381…+0.0498 | 1.05 (+0.20…+1.90) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0931 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0108…+0.0487 | -0.46 (-0.90…+0.11) | 14 | -3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0433…+0.0800 | -0.23 (-1.86…+1.27) | 2 | -7.0 % |
| pra | **degraded** | 0.3242 / 0.2511 (44) | +0.0006…+0.1254 | -0.08 (-0.94…+0.89) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0435…+0.0581 | 0.10 (-0.89…+0.95) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0002…+0.0702 | -0.33 (-0.77…+0.10) | 19 | -14.2 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0171…+0.1296 | 3.50 (+1.77…+5.03) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0115…+0.0635 | 0.11 (-0.70…+1.25) | 14 | +24.0 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.499, assists 0.613, threes 0.911, pra 0.970, points 0.970, rebounds 0.986, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0014…+0.0022 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0228…+0.0621 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0045 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0119…+0.0526 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0060 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0156…+0.0722 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 32 | +21.1 % | 3.38 |
| 2.00–2.50 | 34 | -26.0 % | 2.61 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
