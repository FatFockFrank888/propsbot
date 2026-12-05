# NBA – utvärdering på framåtriktad data (2026-12-05T00:02:44+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 67 | 67 | 58 | 27 | 67 | -3.5 % | -2.7 % | 6.4 | 3.11 (+2.48…+3.81) | 3.05 | 0.93 | +85.1 % | 2.15 | – |
| spel | 674 | 674 | 227 | 33 | 639 | +6.1 % | +5.2 % | 14.5 | 2.28 (+1.97…+2.64) | 2.24 | 0.84 | +77.3 % | 2.33 | – |
| skugga | 2026 | 2026 | 246 | 34 | 1922 | +2.9 % | +3.0 % | 39.8 | 0.99 (+0.80…+1.20) | 0.84 | 0.83 | +67.6 % | 1.72 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.34…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 453 | 1.32 (+0.76…+1.65) | +71.5 % | +1.5 % |
| blocks | **ok** | 31 | 4.45 (+2.98…+5.49) | +96.8 % | +18.5 % |
| pa | **osäker** | 72 | 0.73 (-0.69…+1.29) | +63.9 % | +5.6 % |
| points | **ok** | 912 | 1.31 (+0.78…+1.49) | +68.4 % | +1.6 % |
| pr | **ok** | 137 | 1.67 (+0.85…+2.29) | +75.2 % | +8.6 % |
| pra | **ok** | 53 | 1.12 (+0.35…+2.32) | +69.8 % | -28.2 % |
| ra | **osäker** | 171 | 0.68 (-0.30…+1.12) | +64.7 % | +9.0 % |
| rebounds | **ok** | 550 | 0.99 (+0.70…+1.30) | +70.5 % | -3.0 % |
| steals | **ok** | 77 | 5.34 (+3.93…+8.29) | +93.5 % | +40.5 % |
| threes | **ok** | 311 | 1.27 (+0.63…+1.63) | +67.9 % | +12.8 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 43 | 3.06 | -0.0 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 1 | 3.49 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 275 | 2.57 | +11.4 % |
| spel | borttagen | 79 | 2.62 | -18.6 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 14 | -4.18 | -25.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 807 | 0.65 | +4.6 % |
| skugga | borttagen | 261 | 1.33 | -4.1 % |
| skugga | flyttad linje (för oss) | 246 | 4.86 | +15.2 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0380…+0.0486 | 1.05 (+0.22…+1.91) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0102…+0.0486 | -0.46 (-0.89…+0.13) | 13 | +3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0427…+0.0794 | -0.23 (-1.91…+1.24) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0021…+0.1231 | -0.08 (-0.94…+0.86) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0395…+0.0536 | 0.10 (-0.93…+0.97) | 4 | +50.7 % |
| rebounds | **shadow** | 0.2792 / 0.2488 (102) | -0.0000…+0.0671 | -0.33 (-0.77…+0.12) | 19 | -14.2 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0179…+0.1289 | 3.50 (+1.76…+5.03) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0114…+0.0646 | 0.11 (-0.70…+1.27) | 12 | +30.1 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.502, assists 0.613, threes 0.911, points 0.976, pra 0.976, rebounds 0.985, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0231…+0.0619 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0019…+0.0047 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0122…+0.0526 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0029…+0.0059 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0156…+0.0724 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 31 | +19.3 % | 3.45 |
| 2.00–2.50 | 32 | -21.4 % | 2.81 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
