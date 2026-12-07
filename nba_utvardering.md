# NBA – utvärdering på framåtriktad data (2026-12-07T01:14:40+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 70 | 70 | 60 | 29 | 68 | -4.9 % | -5.1 % | 6.6 | 2.98 (+2.28…+3.68) | 2.91 | 0.93 | +84.3 % | 2.17 | – |
| spel | 694 | 694 | 235 | 35 | 653 | +6.3 % | +5.3 % | 14.5 | 2.30 (+1.99…+2.64) | 2.26 | 0.84 | +77.5 % | 2.34 | – |
| skugga | 2103 | 2103 | 253 | 35 | 1969 | +3.1 % | +3.3 % | 39.8 | 1.02 (+0.83…+1.23) | 0.85 | 0.82 | +67.9 % | 1.70 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.35…+0.37) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 468 | 1.37 (+0.77…+1.72) | +72.3 % | +0.9 % |
| blocks | **ok** | 33 | 4.34 (+3.08…+5.53) | +97.0 % | +18.5 % |
| pa | **osäker** | 76 | 0.77 (-0.53…+1.30) | +64.5 % | +3.9 % |
| points | **ok** | 944 | 1.35 (+0.76…+1.45) | +68.9 % | +1.9 % |
| pr | **ok** | 140 | 1.68 (+0.89…+2.26) | +75.7 % | +7.8 % |
| pra | **ok** | 56 | 1.34 (+0.58…+2.68) | +71.4 % | -28.2 % |
| ra | **osäker** | 177 | 0.75 (-0.19…+1.17) | +65.1 % | +10.1 % |
| rebounds | **ok** | 560 | 0.98 (+0.70…+1.27) | +70.3 % | -2.9 % |
| steals | **ok** | 85 | 5.34 (+4.08…+7.97) | +94.1 % | +38.2 % |
| threes | **ok** | 328 | 1.16 (+0.53…+1.55) | +66.9 % | +14.1 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 45 | 2.85 | -0.0 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 292 | 2.57 | +11.3 % |
| spel | borttagen | 81 | 2.74 | -13.8 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 862 | 0.66 | +4.6 % |
| skugga | borttagen | 280 | 1.40 | -2.9 % |
| skugga | flyttad linje (för oss) | 252 | 4.97 | +15.1 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0384…+0.0501 | 1.05 (+0.21…+1.92) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0091…+0.0477 | -0.46 (-0.89…+0.11) | 14 | -3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0430…+0.0798 | -0.23 (-1.90…+1.32) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0005…+0.1243 | -0.08 (-0.91…+0.87) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0425…+0.0542 | 0.10 (-0.93…+0.97) | 4 | +50.7 % |
| rebounds | **shadow** | 0.2792 / 0.2488 (102) | -0.0004…+0.0678 | -0.33 (-0.78…+0.08) | 19 | -14.2 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0143…+0.1280 | 3.50 (+1.76…+5.03) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0107…+0.0644 | 0.11 (-0.70…+1.27) | 12 | +30.1 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.497, assists 0.617, threes 0.907, pra 0.968, points 0.977, rebounds 0.986, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0231…+0.0619 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0047 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0122…+0.0526 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0060 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0154…+0.0722 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 31 | +19.3 % | 3.38 |
| 2.00–2.50 | 33 | -23.8 % | 2.61 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
