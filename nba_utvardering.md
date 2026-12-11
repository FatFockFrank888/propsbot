# NBA – utvärdering på framåtriktad data (2026-12-11T02:59:19+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 73 | 73 | 62 | 31 | 72 | -4.9 % | -4.8 % | 6.8 | 3.01 (+2.35…+3.68) | 2.95 | 0.93 | +84.9 % | 2.16 | – |
| spel | 739 | 739 | 252 | 38 | 687 | +6.4 % | +5.6 % | 14.5 | 2.30 (+2.00…+2.64) | 2.25 | 0.85 | +77.3 % | 2.40 | – |
| skugga | 2228 | 2228 | 273 | 39 | 2061 | +2.8 % | +3.0 % | 39.8 | 1.03 (+0.83…+1.23) | 0.86 | 0.82 | +68.1 % | 1.72 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.35…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 498 | 1.33 (+0.76…+1.65) | +71.0 % | +3.2 % |
| blocks | **ok** | 37 | 4.33 (+3.10…+5.46) | +97.1 % | +18.2 % |
| pa | **osäker** | 87 | 0.67 (-0.61…+1.09) | +63.1 % | +4.7 % |
| points | **ok** | 979 | 1.38 (+0.80…+1.45) | +69.5 % | +2.1 % |
| pr | **ok** | 152 | 1.55 (+0.65…+2.02) | +73.8 % | +5.1 % |
| pra | **ok** | 65 | 1.32 (+0.57…+2.68) | +71.0 % | -26.9 % |
| ra | **osäker** | 183 | 0.86 (-0.07…+1.27) | +66.3 % | +7.9 % |
| rebounds | **ok** | 592 | 0.99 (+0.70…+1.29) | +70.3 % | -2.6 % |
| steals | **ok** | 99 | 5.12 (+3.98…+7.42) | +94.8 % | +31.2 % |
| threes | **ok** | 348 | 1.17 (+0.54…+1.56) | +67.6 % | +11.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 48 | 2.91 | -0.3 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 329 | 2.53 | +11.3 % |
| spel | borttagen | 82 | 2.72 | -15.1 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 940 | 0.67 | +4.1 % |
| skugga | borttagen | 300 | 1.47 | -3.6 % |
| skugga | flyttad linje (för oss) | 256 | 4.97 | +15.4 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0379…+0.0500 | 1.05 (+0.24…+1.93) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0948 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0102…+0.0486 | -0.46 (-0.88…+0.14) | 14 | -3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0432…+0.0799 | -0.23 (-1.87…+1.27) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0005…+0.1237 | -0.08 (-0.94…+0.86) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0395…+0.0536 | 0.10 (-0.93…+0.97) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0001…+0.0690 | -0.33 (-0.77…+0.10) | 20 | -8.0 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0170…+0.1314 | 3.50 (+1.58…+5.07) | 1 | -100.0 % |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0117…+0.0639 | 0.11 (-0.71…+1.26) | 14 | +24.0 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.502, assists 0.614, threes 0.919, points 0.973, pra 0.973, rebounds 0.986, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0227…+0.0622 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0046 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0118…+0.0518 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0060 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0156…+0.0722 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 33 | +17.4 % | 3.42 |
| 2.00–2.50 | 35 | -22.1 % | 2.65 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
