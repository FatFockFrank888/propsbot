# NBA – utvärdering på framåtriktad data (2026-12-14T01:10:24+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 79 | 79 | 66 | 34 | 78 | +0.7 % | +2.8 % | 6.8 | 2.93 (+2.27…+3.59) | 2.86 | 0.92 | +84.6 % | 2.15 | – |
| spel | 773 | 773 | 267 | 41 | 736 | +7.2 % | +6.0 % | 14.5 | 2.42 (+2.11…+2.76) | 2.39 | 0.85 | +77.9 % | 2.41 | – |
| skugga | 2331 | 2331 | 287 | 41 | 2214 | +2.3 % | +2.2 % | 39.8 | 1.09 (+0.88…+1.30) | 0.91 | 0.82 | +68.7 % | 1.74 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 519 | 1.34 (+0.80…+1.63) | +71.5 % | +4.0 % |
| blocks | **ok** | 43 | 4.83 (+3.43…+6.38) | +97.6 % | +9.6 % |
| pa | **osäker** | 92 | 0.90 (-0.42…+1.30) | +65.2 % | +9.1 % |
| points | **ok** | 1017 | 1.39 (+0.83…+1.45) | +69.8 % | +1.2 % |
| pr | **ok** | 161 | 1.59 (+0.80…+2.08) | +73.9 % | +4.1 % |
| pra | **ok** | 71 | 1.36 (+0.76…+2.62) | +71.4 % | -22.9 % |
| ra | **osäker** | 191 | 0.95 (-0.03…+1.33) | +67.7 % | +9.9 % |
| rebounds | **ok** | 618 | 1.15 (+0.83…+1.57) | +71.4 % | -4.0 % |
| steals | **ok** | 108 | 5.24 (+4.08…+7.31) | +95.4 % | +33.2 % |
| threes | **ok** | 363 | 1.10 (+0.54…+1.45) | +66.8 % | +11.5 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 52 | 2.79 | +5.3 % |
| live | borttagen | 6 | 3.69 | -33.2 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 365 | 2.74 | +12.6 % |
| spel | borttagen | 85 | 2.79 | -15.8 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1034 | 0.76 | +3.0 % |
| skugga | borttagen | 319 | 1.49 | -4.1 % |
| skugga | flyttad linje (för oss) | 265 | 5.02 | +15.1 % |
| skugga | flyttad linje (mot oss) | 61 | -4.31 | -13.3 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 232 | -0.03 | -3.0 % |
| modelltest | borttagen | 146 | 0.30 | +0.5 % |
| modelltest | flyttad linje (för oss) | 112 | 4.43 | +13.5 % |
| modelltest | flyttad linje (mot oss) | 50 | -6.18 | -24.9 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0406…+0.0502 | 1.05 (+0.24…+1.94) | 17 | -20.4 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0948 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0095…+0.0472 | -0.46 (-0.86…+0.14) | 15 | +3.6 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0428…+0.0812 | -0.23 (-1.84…+1.26) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0034…+0.1226 | -0.08 (-0.95…+0.90) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0399…+0.0597 | 0.10 (-0.94…+0.97) | 5 | +63.6 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0014…+0.0683 | -0.33 (-0.77…+0.11) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0135…+0.1280 | 3.50 (+1.78…+5.05) | 1 | -100.0 % |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0103…+0.0660 | 0.11 (-0.68…+1.22) | 15 | +26.4 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.465, assists 0.631, threes 0.918, points 0.968, pra 0.971, rebounds 0.984, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0228…+0.0617 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0047 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0105…+0.0511 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0058 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0162…+0.0731 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 35 | +15.3 % | 3.16 |
| 2.00–2.50 | 39 | -8.4 % | 2.73 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
