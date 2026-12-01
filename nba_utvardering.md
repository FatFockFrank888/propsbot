# NBA – utvärdering på framåtriktad data (2026-12-01T00:49:53+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 61 | 61 | 54 | 24 | 57 | -0.0 % | +1.4 % | 5.7 | 3.23 (+2.45…+4.12) | 3.20 | 0.93 | +86.7 % | 2.40 | – |
| spel | 610 | 610 | 204 | 29 | 566 | +5.8 % | +4.7 % | 14.5 | 2.20 (+1.89…+2.56) | 2.12 | 0.83 | +77.6 % | 2.47 | – |
| skugga | 1847 | 1847 | 220 | 29 | 1717 | +1.9 % | +1.9 % | 39.8 | 0.91 (+0.72…+1.13) | 0.78 | 0.84 | +67.1 % | 1.72 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.37…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 409 | 1.35 (+0.75…+1.80) | +72.8 % | +3.7 % |
| blocks | **ok** | 25 | 3.93 (+2.74…+4.68) | +96.0 % | +20.2 % |
| pa | **osäker** | 59 | 0.62 (-1.13…+0.97) | +61.0 % | +0.6 % |
| points | **ok** | 857 | 1.27 (+0.77…+1.47) | +68.0 % | +0.8 % |
| pr | **ok** | 120 | 1.62 (+0.73…+2.37) | +73.3 % | -2.7 % |
| pra | **ok** | 49 | 1.19 (+0.42…+2.46) | +69.4 % | -25.0 % |
| ra | **osäker** | 147 | 0.67 (-0.46…+1.29) | +64.1 % | +12.4 % |
| rebounds | **ok** | 510 | 0.96 (+0.64…+1.31) | +70.6 % | -1.9 % |
| steals | **ok** | 58 | 4.07 (+3.10…+6.51) | +93.1 % | +41.8 % |
| threes | **ok** | 284 | 1.25 (+0.61…+1.66) | +67.9 % | +8.7 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 38 | 3.30 | +0.9 % |
| live | borttagen | 4 | 3.62 | -53.5 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 213 | 2.39 | +10.0 % |
| spel | borttagen | 73 | 2.62 | -17.7 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +2.9 % |
| spel | flyttad linje (mot oss) | 12 | -3.98 | -13.3 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 668 | 0.50 | +1.7 % |
| skugga | borttagen | 222 | 1.26 | -4.5 % |
| skugga | flyttad linje (för oss) | 231 | 4.81 | +15.6 % |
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
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0032…+0.0687 | -0.33 (-0.80…+0.11) | 17 | -4.1 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0141…+0.1269 | 3.50 (+1.77…+5.20) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0125…+0.0665 | 0.11 (-0.69…+1.28) | 10 | +18.5 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.506, assists 0.634, threes 0.914, pra 0.969, points 0.971, rebounds 0.988, pr 1.000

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
| 2.00–2.50 | 26 | -11.0 % | 2.97 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
