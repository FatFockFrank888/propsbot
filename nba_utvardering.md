# NBA – utvärdering på framåtriktad data (2026-12-04T00:42:08+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 67 | 67 | 58 | 27 | 64 | -4.9 % | -2.5 % | 6.3 | 3.18 (+2.50…+3.91) | 3.12 | 0.92 | +85.9 % | 2.20 | – |
| spel | 665 | 665 | 226 | 33 | 630 | +5.8 % | +4.9 % | 14.5 | 2.22 (+1.93…+2.55) | 2.17 | 0.84 | +77.4 % | 2.37 | – |
| skugga | 2009 | 2009 | 244 | 33 | 1897 | +2.8 % | +3.0 % | 39.8 | 0.96 (+0.78…+1.18) | 0.81 | 0.83 | +67.4 % | 1.70 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.41) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 447 | 1.32 (+0.77…+1.68) | +71.9 % | +2.0 % |
| blocks | **ok** | 31 | 4.45 (+3.00…+5.51) | +96.8 % | +18.5 % |
| pa | **osäker** | 71 | 0.74 (-0.76…+1.23) | +64.3 % | +4.2 % |
| points | **ok** | 905 | 1.29 (+0.76…+1.45) | +68.4 % | +1.6 % |
| pr | **ok** | 137 | 1.66 (+0.82…+2.29) | +75.4 % | +6.4 % |
| pra | **ok** | 53 | 1.14 (+0.35…+2.34) | +68.6 % | -29.4 % |
| ra | **osäker** | 170 | 0.69 (-0.31…+1.10) | +64.2 % | +11.3 % |
| rebounds | **ok** | 546 | 0.97 (+0.66…+1.26) | +70.4 % | -2.6 % |
| steals | **ok** | 73 | 4.61 (+3.48…+7.21) | +93.0 % | +39.0 % |
| threes | **ok** | 308 | 1.26 (+0.62…+1.65) | +67.7 % | +11.3 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 41 | 3.18 | -4.3 % |
| live | borttagen | 5 | 3.83 | -62.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 264 | 2.45 | +10.2 % |
| spel | borttagen | 76 | 2.64 | -17.2 % |
| spel | flyttad linje (för oss) | 49 | 4.53 | +0.6 % |
| spel | flyttad linje (mot oss) | 13 | -4.77 | -20.0 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 781 | 0.60 | +4.5 % |
| skugga | borttagen | 257 | 1.31 | -4.1 % |
| skugga | flyttad linje (för oss) | 242 | 4.85 | +15.0 % |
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
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0368…+0.0511 | 1.05 (+0.24…+1.91) | 15 | -38.3 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0931 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0092…+0.0467 | -0.46 (-0.85…+0.15) | 13 | +3.7 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0433…+0.0794 | -0.23 (-1.85…+1.29) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0074…+0.1258 | -0.08 (-0.93…+0.83) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0420…+0.0547 | 0.10 (-0.91…+0.96) | 4 | +50.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0013…+0.0680 | -0.33 (-0.79…+0.11) | 18 | -9.4 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0173…+0.1210 | 3.50 (+1.77…+5.23) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0101…+0.0661 | 0.11 (-0.76…+1.27) | 10 | +18.5 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.513, assists 0.635, threes 0.912, points 0.970, pra 0.970, rebounds 0.982, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0021 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0232…+0.0620 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0020…+0.0048 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0129…+0.0525 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0029…+0.0060 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0156…+0.0722 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 29 | +14.6 % | 3.64 |
| 2.00–2.50 | 31 | -18.9 % | 2.79 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
