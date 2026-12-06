# NBA – utvärdering på framåtriktad data (2026-12-06T14:21:20+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 70 | 70 | 60 | 29 | 68 | -4.9 % | -5.1 % | 6.6 | 3.12 (+2.48…+3.81) | 3.06 | 0.93 | +85.3 % | 2.16 | – |
| spel | 684 | 684 | 232 | 35 | 652 | +6.5 % | +5.4 % | 14.5 | 2.29 (+1.98…+2.65) | 2.24 | 0.84 | +77.3 % | 2.33 | – |
| skugga | 2071 | 2071 | 253 | 35 | 1962 | +3.0 % | +3.2 % | 39.8 | 1.00 (+0.80…+1.21) | 0.85 | 0.83 | +67.7 % | 1.72 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.35…+0.38) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 463 | 1.34 (+0.74…+1.65) | +71.9 % | +1.1 % |
| blocks | **ok** | 31 | 4.45 (+2.97…+5.53) | +96.8 % | +18.5 % |
| pa | **osäker** | 76 | 0.78 (-0.56…+1.36) | +64.9 % | +3.9 % |
| points | **ok** | 930 | 1.33 (+0.80…+1.48) | +68.6 % | +2.0 % |
| pr | **ok** | 138 | 1.69 (+0.87…+2.28) | +75.4 % | +7.8 % |
| pra | **ok** | 55 | 1.12 (+0.37…+2.26) | +69.8 % | -28.2 % |
| ra | **osäker** | 174 | 0.69 (-0.32…+1.10) | +64.9 % | +10.1 % |
| rebounds | **ok** | 555 | 0.98 (+0.70…+1.27) | +70.6 % | -3.0 % |
| steals | **ok** | 79 | 5.39 (+4.03…+8.37) | +93.7 % | +38.2 % |
| threes | **ok** | 324 | 1.24 (+0.61…+1.67) | +67.0 % | +13.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 43 | 3.06 | -0.0 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 279 | 2.56 | +11.7 % |
| spel | borttagen | 80 | 2.72 | -13.8 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 828 | 0.65 | +4.4 % |
| skugga | borttagen | 267 | 1.39 | -3.9 % |
| skugga | flyttad linje (för oss) | 248 | 4.90 | +15.6 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0370…+0.0480 | 1.05 (+0.28…+1.92) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0097…+0.0480 | -0.46 (-0.89…+0.13) | 14 | -3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0424…+0.0800 | -0.23 (-1.86…+1.22) | 2 | -7.0 % |
| pra | **degraded** | 0.3242 / 0.2511 (44) | +0.0003…+0.1245 | -0.08 (-0.95…+0.88) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0425…+0.0538 | 0.10 (-0.94…+0.97) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0004…+0.0683 | -0.33 (-0.77…+0.12) | 19 | -14.2 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0167…+0.1289 | 3.50 (+1.67…+5.03) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0112…+0.0640 | 0.11 (-0.69…+1.24) | 12 | +30.1 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.497, assists 0.608, threes 0.910, points 0.973, pra 0.974, rebounds 0.985, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0020 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0228…+0.0621 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0046 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0118…+0.0511 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0059 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0150…+0.0733 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 31 | +19.3 % | 3.45 |
| 2.00–2.50 | 33 | -23.8 % | 2.84 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
