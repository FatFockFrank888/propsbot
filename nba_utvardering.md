# NBA – utvärdering på framåtriktad data (2026-12-03T02:54:00+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 64 | 64 | 57 | 26 | 62 | -1.8 % | -0.9 % | 6.2 | 3.18 (+2.50…+3.91) | 3.12 | 0.92 | +85.9 % | 2.20 | – |
| spel | 656 | 656 | 222 | 31 | 605 | +6.4 % | +5.9 % | 14.5 | 2.24 (+1.93…+2.57) | 2.20 | 0.84 | +77.5 % | 2.39 | – |
| skugga | 1981 | 1981 | 239 | 31 | 1821 | +2.3 % | +2.3 % | 39.8 | 0.96 (+0.78…+1.18) | 0.82 | 0.83 | +67.4 % | 1.70 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.41) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 443 | 1.33 (+0.79…+1.70) | +72.0 % | +3.6 % |
| blocks | **ok** | 31 | 4.45 (+2.97…+5.55) | +96.8 % | +20.2 % |
| pa | **osäker** | 70 | 0.70 (-0.80…+1.18) | +63.8 % | +0.2 % |
| points | **ok** | 897 | 1.27 (+0.74…+1.44) | +68.2 % | +1.6 % |
| pr | **ok** | 134 | 1.66 (+0.79…+2.29) | +75.0 % | +3.4 % |
| pra | **ok** | 51 | 1.14 (+0.36…+2.34) | +68.6 % | -29.4 % |
| ra | **osäker** | 165 | 0.73 (-0.30…+1.21) | +64.4 % | +11.7 % |
| rebounds | **ok** | 538 | 1.01 (+0.69…+1.31) | +70.6 % | -2.1 % |
| steals | **ok** | 70 | 4.63 (+3.47…+7.25) | +92.9 % | +34.6 % |
| threes | **ok** | 302 | 1.26 (+0.64…+1.67) | +67.7 % | +10.2 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 41 | 3.18 | -1.9 % |
| live | borttagen | 5 | 3.83 | -53.5 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 260 | 2.50 | +11.5 % |
| spel | borttagen | 76 | 2.64 | -17.5 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 13 | -4.77 | -13.3 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 772 | 0.62 | +3.4 % |
| skugga | borttagen | 255 | 1.31 | -4.8 % |
| skugga | flyttad linje (för oss) | 239 | 4.83 | +14.3 % |
| skugga | flyttad linje (mot oss) | 58 | -4.49 | -10.7 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 232 | -0.03 | -3.0 % |
| modelltest | borttagen | 146 | 0.30 | +0.5 % |
| modelltest | flyttad linje (för oss) | 112 | 4.43 | +13.5 % |
| modelltest | flyttad linje (mot oss) | 50 | -6.18 | -24.9 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0369…+0.0519 | 1.05 (+0.23…+1.90) | 13 | -28.8 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0096…+0.0487 | -0.46 (-0.86…+0.17) | 13 | +3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0432…+0.0791 | -0.23 (-1.86…+1.21) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0073…+0.1258 | -0.08 (-0.94…+0.83) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0418…+0.0567 | 0.10 (-0.93…+0.97) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0032…+0.0687 | -0.33 (-0.80…+0.11) | 18 | -9.4 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0173…+0.1228 | 3.50 (+1.79…+5.25) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0118…+0.0656 | 0.11 (-0.72…+1.28) | 10 | +18.5 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.522, assists 0.633, threes 0.906, pra 0.969, points 0.970, rebounds 0.988, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0218…+0.0617 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0020…+0.0048 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0118…+0.0531 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0059 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0154…+0.0732 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 28 | +18.7 % | 3.64 |
| 2.00–2.50 | 30 | -16.2 % | 2.79 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
