# NBA – utvärdering på framåtriktad data (2026-12-03T00:57:06+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 64 | 64 | 57 | 26 | 62 | -1.8 % | -0.9 % | 6.2 | 3.18 (+2.49…+3.92) | 3.12 | 0.92 | +85.7 % | 2.25 | – |
| spel | 655 | 655 | 222 | 31 | 605 | +6.4 % | +5.9 % | 14.5 | 2.25 (+1.93…+2.58) | 2.17 | 0.84 | +77.6 % | 2.41 | – |
| skugga | 1976 | 1976 | 239 | 31 | 1821 | +2.3 % | +2.3 % | 39.8 | 0.94 (+0.76…+1.15) | 0.81 | 0.83 | +67.3 % | 1.70 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.35…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 442 | 1.33 (+0.76…+1.71) | +72.1 % | +3.6 % |
| blocks | **ok** | 31 | 4.37 (+2.97…+5.57) | +96.6 % | +20.2 % |
| pa | **osäker** | 69 | 0.70 (-0.84…+1.13) | +63.6 % | +0.2 % |
| points | **ok** | 897 | 1.31 (+0.80…+1.50) | +68.6 % | +1.6 % |
| pr | **ok** | 134 | 1.61 (+0.74…+2.29) | +74.2 % | +3.4 % |
| pra | **ok** | 51 | 1.14 (+0.34…+2.34) | +68.6 % | -29.4 % |
| ra | **osäker** | 165 | 0.64 (-0.32…+1.12) | +63.1 % | +11.7 % |
| rebounds | **ok** | 536 | 0.99 (+0.67…+1.31) | +70.7 % | -2.1 % |
| steals | **ok** | 68 | 4.08 (+3.23…+6.31) | +92.4 % | +34.6 % |
| threes | **ok** | 302 | 1.27 (+0.62…+1.69) | +67.4 % | +10.2 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 40 | 3.18 | -1.9 % |
| live | borttagen | 5 | 3.83 | -53.5 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 245 | 2.47 | +11.5 % |
| spel | borttagen | 75 | 2.63 | -17.5 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 12 | -3.98 | -13.3 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 743 | 0.57 | +3.4 % |
| skugga | borttagen | 240 | 1.29 | -4.8 % |
| skugga | flyttad linje (för oss) | 236 | 4.79 | +14.3 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0364…+0.0521 | 1.05 (+0.24…+1.92) | 13 | -28.8 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0931 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0096…+0.0487 | -0.46 (-0.87…+0.16) | 13 | +3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0433…+0.0781 | -0.23 (-1.90…+1.26) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0026…+0.1246 | -0.08 (-0.94…+0.83) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0391…+0.0546 | 0.10 (-0.89…+0.96) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0032…+0.0687 | -0.33 (-0.76…+0.13) | 18 | -9.4 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0173…+0.1228 | 3.50 (+1.74…+5.14) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0116…+0.0658 | 0.11 (-0.71…+1.28) | 10 | +18.5 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.511, assists 0.631, threes 0.912, pra 0.972, points 0.972, rebounds 0.988, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0022 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0233…+0.0619 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0020…+0.0048 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0118…+0.0531 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0029…+0.0060 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0156…+0.0722 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 28 | +18.7 % | 3.64 |
| 2.00–2.50 | 30 | -16.2 % | 2.77 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
