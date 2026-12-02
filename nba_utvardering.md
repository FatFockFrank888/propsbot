# NBA – utvärdering på framåtriktad data (2026-12-02T16:18:02+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 62 | 62 | 55 | 25 | 62 | -1.8 % | -0.9 % | 6.2 | 3.15 (+2.46…+3.86) | 3.12 | 0.94 | +85.5 % | 2.30 | – |
| spel | 638 | 638 | 216 | 31 | 605 | +6.4 % | +5.9 % | 14.5 | 2.21 (+1.90…+2.56) | 2.13 | 0.84 | +77.4 % | 2.44 | – |
| skugga | 1932 | 1932 | 238 | 31 | 1821 | +2.3 % | +2.3 % | 39.8 | 0.93 (+0.75…+1.15) | 0.80 | 0.83 | +67.2 % | 1.70 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.40) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 432 | 1.31 (+0.76…+1.72) | +72.0 % | +3.6 % |
| blocks | **ok** | 25 | 3.93 (+2.79…+4.70) | +96.0 % | +20.2 % |
| pa | **osäker** | 67 | 0.70 (-0.86…+1.16) | +63.1 % | +0.2 % |
| points | **ok** | 883 | 1.31 (+0.81…+1.49) | +68.4 % | +1.6 % |
| pr | **ok** | 127 | 1.71 (+0.91…+2.41) | +75.2 % | +3.4 % |
| pra | **ok** | 51 | 1.14 (+0.34…+2.37) | +68.6 % | -29.4 % |
| ra | **osäker** | 159 | 0.58 (-0.44…+1.05) | +62.9 % | +11.7 % |
| rebounds | **ok** | 529 | 0.98 (+0.67…+1.30) | +70.5 % | -2.1 % |
| steals | **ok** | 66 | 4.08 (+3.23…+6.26) | +92.4 % | +34.6 % |
| threes | **ok** | 293 | 1.27 (+0.61…+1.73) | +67.4 % | +10.2 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 40 | 3.18 | -1.9 % |
| live | borttagen | 4 | 3.62 | -53.5 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 241 | 2.38 | +11.5 % |
| spel | borttagen | 74 | 2.60 | -17.5 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 12 | -3.98 | -13.3 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 726 | 0.55 | +3.4 % |
| skugga | borttagen | 237 | 1.29 | -4.8 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0364…+0.0526 | 1.05 (+0.26…+1.87) | 13 | -28.8 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0095…+0.0485 | -0.46 (-0.87…+0.15) | 13 | +3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0430…+0.0778 | -0.23 (-1.85…+1.29) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0074…+0.1258 | -0.08 (-0.94…+0.87) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0398…+0.0530 | 0.10 (-0.87…+0.93) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0015…+0.0676 | -0.33 (-0.78…+0.11) | 18 | -9.4 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0166…+0.1285 | 3.50 (+1.78…+5.20) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0124…+0.0649 | 0.11 (-0.72…+1.28) | 10 | +18.5 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.501, assists 0.635, threes 0.901, pra 0.969, points 0.973, rebounds 0.984, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0014…+0.0022 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0229…+0.0618 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0049 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0126…+0.0531 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0059 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0156…+0.0719 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 28 | +18.7 % | 3.61 |
| 2.00–2.50 | 30 | -16.2 % | 2.77 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
