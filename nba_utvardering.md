# NBA – utvärdering på framåtriktad data (2026-12-09T08:11:03+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 72 | 72 | 61 | 30 | 72 | -4.9 % | -4.8 % | 6.8 | 2.96 (+2.30…+3.66) | 2.90 | 0.93 | +84.7 % | 2.19 | – |
| spel | 715 | 715 | 240 | 37 | 687 | +6.4 % | +5.6 % | 14.5 | 2.30 (+1.99…+2.63) | 2.26 | 0.84 | +77.3 % | 2.39 | – |
| skugga | 2149 | 2149 | 259 | 37 | 2061 | +2.8 % | +3.0 % | 39.8 | 1.02 (+0.83…+1.22) | 0.85 | 0.82 | +67.9 % | 1.73 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.38) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 483 | 1.32 (+0.75…+1.63) | +71.1 % | +3.2 % |
| blocks | **ok** | 34 | 4.33 (+3.10…+5.47) | +97.1 % | +18.2 % |
| pa | **osäker** | 80 | 0.68 (-0.67…+1.14) | +63.7 % | +4.7 % |
| points | **ok** | 953 | 1.36 (+0.78…+1.45) | +69.0 % | +2.1 % |
| pr | **ok** | 143 | 1.58 (+0.71…+2.08) | +74.1 % | +5.1 % |
| pra | **ok** | 60 | 1.35 (+0.58…+2.64) | +71.7 % | -26.9 % |
| ra | **osäker** | 179 | 0.80 (-0.16…+1.24) | +65.7 % | +7.9 % |
| rebounds | **ok** | 576 | 1.00 (+0.73…+1.30) | +70.7 % | -2.6 % |
| steals | **ok** | 91 | 5.31 (+4.16…+7.74) | +94.5 % | +31.2 % |
| threes | **ok** | 337 | 1.15 (+0.52…+1.56) | +67.2 % | +11.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 47 | 2.84 | -0.3 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 313 | 2.55 | +11.3 % |
| spel | borttagen | 82 | 2.72 | -15.1 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 15 | -3.66 | -30.7 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 898 | 0.65 | +4.1 % |
| skugga | borttagen | 289 | 1.41 | -3.6 % |
| skugga | flyttad linje (för oss) | 255 | 4.96 | +15.4 % |
| skugga | flyttad linje (mot oss) | 60 | -4.37 | -11.8 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 232 | -0.03 | -3.0 % |
| modelltest | borttagen | 146 | 0.30 | +0.5 % |
| modelltest | flyttad linje (för oss) | 112 | 4.43 | +13.5 % |
| modelltest | flyttad linje (mot oss) | 50 | -6.18 | -24.9 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0374…+0.0469 | 1.05 (+0.27…+1.92) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0931 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0084…+0.0484 | -0.46 (-0.88…+0.10) | 14 | -3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0430…+0.0794 | -0.23 (-1.90…+1.33) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0003…+0.1242 | -0.08 (-0.93…+0.87) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0431…+0.0566 | 0.10 (-0.93…+0.95) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0007…+0.0664 | -0.33 (-0.78…+0.08) | 20 | -8.0 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0205…+0.1289 | 3.50 (+1.56…+5.12) | 1 | -100.0 % |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0123…+0.0641 | 0.11 (-0.69…+1.24) | 14 | +24.0 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.495, assists 0.612, threes 0.912, points 0.973, pra 0.975, rebounds 0.982, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0229…+0.0619 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0020…+0.0047 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0122…+0.0526 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0030…+0.0058 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0156…+0.0732 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 33 | +17.4 % | 3.42 |
| 2.00–2.50 | 35 | -22.1 % | 2.55 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
