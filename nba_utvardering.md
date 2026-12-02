# NBA – utvärdering på framåtriktad data (2026-12-02T04:09:49+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 62 | 62 | 55 | 25 | 61 | -3.3 % | -2.1 % | 6.2 | 3.13 (+2.41…+3.86) | 3.09 | 0.93 | +85.2 % | 2.34 | – |
| spel | 632 | 632 | 212 | 30 | 590 | +6.1 % | +5.4 % | 14.5 | 2.20 (+1.88…+2.54) | 2.13 | 0.84 | +77.3 % | 2.44 | – |
| skugga | 1901 | 1901 | 228 | 30 | 1792 | +2.0 % | +2.0 % | 39.8 | 0.93 (+0.74…+1.14) | 0.80 | 0.83 | +67.2 % | 1.70 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.41) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 427 | 1.31 (+0.75…+1.71) | +72.0 % | +3.2 % |
| blocks | **ok** | 25 | 3.93 (+2.79…+4.70) | +96.0 % | +20.2 % |
| pa | **osäker** | 65 | 0.70 (-0.84…+1.12) | +63.1 % | -4.6 % |
| points | **ok** | 871 | 1.30 (+0.79…+1.48) | +68.3 % | +0.9 % |
| pr | **ok** | 125 | 1.71 (+0.93…+2.42) | +75.2 % | +2.1 % |
| pra | **ok** | 51 | 1.14 (+0.32…+2.34) | +68.6 % | -28.0 % |
| ra | **osäker** | 152 | 0.58 (-0.44…+1.05) | +62.9 % | +11.1 % |
| rebounds | **ok** | 523 | 0.98 (+0.67…+1.29) | +70.5 % | -2.2 % |
| steals | **ok** | 66 | 4.08 (+3.21…+6.29) | +92.4 % | +41.8 % |
| threes | **ok** | 290 | 1.27 (+0.59…+1.73) | +67.4 % | +10.8 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 39 | 3.14 | -4.2 % |
| live | borttagen | 4 | 3.62 | -53.5 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 240 | 2.37 | +11.2 % |
| spel | borttagen | 74 | 2.60 | -19.3 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 12 | -3.98 | -13.3 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 726 | 0.55 | +2.4 % |
| skugga | borttagen | 237 | 1.29 | -3.9 % |
| skugga | flyttad linje (för oss) | 235 | 4.81 | +14.3 % |
| skugga | flyttad linje (mot oss) | 56 | -4.48 | -10.7 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 232 | -0.03 | -3.0 % |
| modelltest | borttagen | 146 | 0.30 | +0.5 % |
| modelltest | flyttad linje (för oss) | 112 | 4.43 | +13.5 % |
| modelltest | flyttad linje (mot oss) | 50 | -6.18 | -24.9 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0371…+0.0546 | 1.05 (+0.23…+1.87) | 13 | -28.8 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0094…+0.0481 | -0.46 (-0.87…+0.13) | 12 | -3.3 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0430…+0.0779 | -0.23 (-1.90…+1.26) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0054…+0.1232 | -0.08 (-0.95…+0.88) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0398…+0.0548 | 0.10 (-0.88…+0.94) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0024…+0.0667 | -0.33 (-0.80…+0.11) | 18 | -9.4 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0173…+0.1210 | 3.50 (+1.77…+5.25) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0110…+0.0655 | 0.11 (-0.72…+1.28) | 10 | +18.5 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.507, assists 0.634, threes 0.901, points 0.967, pra 0.974, rebounds 0.986, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0223…+0.0616 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0021…+0.0049 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0126…+0.0528 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0029…+0.0059 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0154…+0.0726 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 27 | +16.1 % | 3.57 |
| 2.00–2.50 | 30 | -16.2 % | 2.77 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
