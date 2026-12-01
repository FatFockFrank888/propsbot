# NBA – utvärdering på framåtriktad data (2026-12-01T00:14:20+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 61 | 61 | 54 | 24 | 57 | -0.0 % | +1.4 % | 5.7 | 3.20 (+2.43…+4.12) | 3.17 | 0.93 | +86.2 % | 2.25 | – |
| spel | 608 | 608 | 204 | 29 | 566 | +5.8 % | +4.7 % | 14.5 | 2.20 (+1.87…+2.56) | 2.12 | 0.83 | +77.5 % | 2.42 | – |
| skugga | 1843 | 1843 | 220 | 29 | 1717 | +1.9 % | +1.9 % | 39.8 | 0.91 (+0.72…+1.13) | 0.78 | 0.84 | +67.1 % | 1.70 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.37…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 409 | 1.34 (+0.71…+1.76) | +72.6 % | +3.7 % |
| blocks | **ok** | 25 | 3.93 (+2.76…+4.67) | +96.0 % | +20.2 % |
| pa | **osäker** | 59 | 0.80 (-1.02…+1.13) | +63.2 % | +0.6 % |
| points | **ok** | 855 | 1.26 (+0.76…+1.47) | +68.1 % | +0.8 % |
| pr | **ok** | 120 | 1.62 (+0.72…+2.40) | +73.3 % | -2.7 % |
| pra | **ok** | 49 | 1.11 (+0.28…+2.28) | +68.8 % | -25.0 % |
| ra | **osäker** | 147 | 0.64 (-0.44…+1.22) | +63.8 % | +12.4 % |
| rebounds | **ok** | 508 | 0.94 (+0.61…+1.28) | +70.3 % | -1.9 % |
| steals | **ok** | 58 | 4.07 (+3.01…+6.61) | +93.1 % | +41.8 % |
| threes | **ok** | 282 | 1.26 (+0.56…+1.67) | +67.6 % | +8.7 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 36 | 3.26 | +0.9 % |
| live | borttagen | 4 | 3.62 | -53.5 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 206 | 2.39 | +10.0 % |
| spel | borttagen | 73 | 2.62 | -17.7 % |
| spel | flyttad linje (för oss) | 48 | 4.56 | +2.9 % |
| spel | flyttad linje (mot oss) | 12 | -3.98 | -13.3 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 656 | 0.50 | +1.7 % |
| skugga | borttagen | 217 | 1.28 | -4.5 % |
| skugga | flyttad linje (för oss) | 229 | 4.79 | +15.6 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0373…+0.0529 | 1.05 (+0.22…+1.90) | 12 | -22.8 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0091…+0.0476 | -0.46 (-0.87…+0.17) | 12 | -3.3 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0430…+0.0794 | -0.23 (-1.82…+1.31) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0046…+0.1264 | -0.08 (-0.95…+0.83) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0407…+0.0568 | 0.10 (-0.90…+0.96) | 2 | +100.5 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0021…+0.0674 | -0.33 (-0.78…+0.12) | 17 | -4.1 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0144…+0.1246 | 3.50 (+1.68…+5.19) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0127…+0.0648 | 0.11 (-0.72…+1.32) | 10 | +18.5 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.506, assists 0.634, threes 0.913, pra 0.969, points 0.971, rebounds 0.985, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0022 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0224…+0.0620 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0021…+0.0047 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0124…+0.0525 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0029…+0.0059 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0154…+0.0722 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 27 | +16.1 % | 3.57 |
| 2.00–2.50 | 26 | -11.0 % | 2.89 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
