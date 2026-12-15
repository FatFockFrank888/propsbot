# NBA – utvärdering på framåtriktad data (2026-12-15T00:02:06+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 82 | 82 | 69 | 35 | 79 | -0.5 % | +1.7 % | 6.8 | 2.84 (+2.17…+3.51) | 2.77 | 0.93 | +83.8 % | 2.09 | – |
| spel | 793 | 793 | 275 | 42 | 745 | +6.8 % | +5.4 % | 14.5 | 2.43 (+2.14…+2.76) | 2.38 | 0.85 | +78.0 % | 2.38 | – |
| skugga | 2408 | 2408 | 298 | 42 | 2239 | +2.2 % | +2.1 % | 39.8 | 1.09 (+0.90…+1.30) | 0.91 | 0.82 | +68.6 % | 1.74 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 536 | 1.38 (+0.82…+1.64) | +71.5 % | +3.8 % |
| blocks | **ok** | 44 | 4.61 (+3.22…+6.11) | +97.7 % | +13.0 % |
| pa | **osäker** | 98 | 0.93 (-0.42…+1.27) | +66.0 % | +10.1 % |
| points | **ok** | 1044 | 1.40 (+0.83…+1.43) | +69.7 % | +1.3 % |
| pr | **ok** | 166 | 1.60 (+0.82…+2.07) | +74.2 % | +4.1 % |
| pra | **ok** | 77 | 1.21 (+0.47…+2.33) | +71.2 % | -20.6 % |
| ra | **osäker** | 197 | 0.95 (-0.02…+1.31) | +67.5 % | +9.3 % |
| rebounds | **ok** | 631 | 1.14 (+0.82…+1.56) | +71.3 % | -4.5 % |
| steals | **ok** | 117 | 5.23 (+4.14…+7.21) | +95.5 % | +28.3 % |
| threes | **ok** | 373 | 1.09 (+0.50…+1.45) | +66.8 % | +11.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 54 | 2.66 | +3.4 % |
| live | borttagen | 6 | 3.69 | -33.2 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 372 | 2.72 | +11.7 % |
| spel | borttagen | 90 | 2.89 | -15.8 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1054 | 0.77 | +2.6 % |
| skugga | borttagen | 325 | 1.53 | -3.0 % |
| skugga | flyttad linje (för oss) | 265 | 5.02 | +15.1 % |
| skugga | flyttad linje (mot oss) | 62 | -4.36 | -14.7 % |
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
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0095…+0.0472 | -0.46 (-0.86…+0.14) | 16 | -2.9 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0434…+0.0803 | -0.23 (-1.85…+1.25) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0052…+0.1249 | -0.08 (-0.95…+0.88) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0416…+0.0593 | 0.10 (-0.95…+0.98) | 5 | +63.6 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0029…+0.0686 | -0.33 (-0.78…+0.11) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0135…+0.1280 | 3.50 (+1.76…+5.04) | 1 | -100.0 % |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0132…+0.0640 | 0.11 (-0.66…+1.24) | 15 | +26.4 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.475, assists 0.631, threes 0.928, points 0.968, pra 0.969, rebounds 0.986, pr 1.000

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
| 1.60–2.00 | 36 | +12.1 % | 3.03 |
| 2.00–2.50 | 39 | -8.4 % | 2.66 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
