# NBA – utvärdering på framåtriktad data (2026-12-13T02:11:16+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 77 | 77 | 64 | 33 | 76 | +1.3 % | +2.7 % | 6.8 | 3.03 (+2.35…+3.74) | 2.98 | 0.92 | +85.5 % | 2.24 | – |
| spel | 757 | 757 | 261 | 40 | 717 | +7.0 % | +5.9 % | 14.5 | 2.34 (+2.05…+2.66) | 2.29 | 0.85 | +77.6 % | 2.42 | – |
| skugga | 2290 | 2290 | 281 | 40 | 2160 | +2.6 % | +2.7 % | 39.8 | 1.06 (+0.86…+1.28) | 0.88 | 0.82 | +68.4 % | 1.74 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.39) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 515 | 1.34 (+0.76…+1.63) | +71.3 % | +3.4 % |
| blocks | **ok** | 38 | 4.96 (+3.42…+6.62) | +97.4 % | +15.8 % |
| pa | **osäker** | 90 | 0.82 (-0.55…+1.15) | +64.0 % | +10.6 % |
| points | **ok** | 1006 | 1.39 (+0.82…+1.45) | +69.7 % | +1.8 % |
| pr | **ok** | 155 | 1.59 (+0.73…+2.08) | +74.2 % | +5.0 % |
| pra | **ok** | 68 | 1.33 (+0.65…+2.63) | +70.1 % | -28.5 % |
| ra | **osäker** | 189 | 0.94 (-0.07…+1.31) | +67.6 % | +9.4 % |
| rebounds | **ok** | 603 | 1.05 (+0.76…+1.36) | +70.8 % | -3.1 % |
| steals | **ok** | 103 | 5.00 (+3.86…+7.19) | +95.1 % | +36.6 % |
| threes | **ok** | 357 | 1.13 (+0.56…+1.51) | +66.9 % | +10.7 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 50 | 2.95 | +6.4 % |
| live | borttagen | 6 | 3.69 | -33.2 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 349 | 2.59 | +12.6 % |
| spel | borttagen | 85 | 2.79 | -15.8 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1001 | 0.71 | +3.6 % |
| skugga | borttagen | 313 | 1.49 | -3.8 % |
| skugga | flyttad linje (för oss) | 263 | 4.98 | +16.2 % |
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
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0014…+0.0683 | -0.33 (-0.77…+0.11) | 20 | -8.0 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0173…+0.1237 | 3.50 (+1.75…+5.04) | 1 | -100.0 % |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0091…+0.0651 | 0.11 (-0.68…+1.22) | 14 | +24.0 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.465, assists 0.631, threes 0.926, points 0.968, pra 0.971, rebounds 0.984, pr 1.000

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
| 1.60–2.00 | 33 | +17.4 % | 3.42 |
| 2.00–2.50 | 39 | -8.4 % | 2.73 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
