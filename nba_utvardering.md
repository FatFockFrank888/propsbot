# NBA – utvärdering på framåtriktad data (2026-12-31T01:46:59+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 127 | 127 | 107 | 47 | 122 | +0.5 % | +2.4 % | 6.8 | 2.89 (+2.24…+3.54) | 2.88 | 0.86 | +83.2 % | 2.19 | – |
| spel | 1085 | 1085 | 376 | 57 | 1040 | +5.8 % | +4.6 % | 16.7 | 2.49 (+2.24…+2.76) | 2.40 | 0.85 | +77.8 % | 2.12 | – |
| skugga | 3390 | 3390 | 414 | 57 | 3210 | +1.2 % | +1.1 % | 49.8 | 1.18 (+1.02…+1.36) | 0.98 | 0.81 | +69.5 % | 1.81 | – |
| modelltest | 1315 | 1315 | 185 | 27 | 1218 | +4.0 % | +3.9 % | 38.5 | -0.12 (-0.44…+0.26) | -0.18 | 0.81 | +45.1 % | 1.56 | 0.2747 / 0.2451 (720) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 744 | 1.36 (+0.81…+1.44) | +69.9 % | -0.7 % |
| blocks | **ok** | 137 | 4.45 (+3.47…+5.56) | +92.7 % | +12.7 % |
| pa | **osäker** | 153 | 1.17 (-0.04…+1.26) | +67.3 % | +8.4 % |
| points | **ok** | 1306 | 1.45 (+0.90…+1.46) | +71.2 % | +0.5 % |
| pr | **ok** | 267 | 1.67 (+0.92…+1.94) | +74.7 % | +3.3 % |
| pra | **ok** | 107 | 1.41 (+0.73…+2.15) | +71.0 % | -12.7 % |
| ra | **ok** | 299 | 1.00 (+0.35…+1.23) | +69.4 % | +2.9 % |
| rebounds | **ok** | 837 | 1.13 (+0.84…+1.45) | +71.5 % | -4.3 % |
| steals | **ok** | 228 | 4.61 (+3.79…+5.92) | +93.3 % | +17.4 % |
| threes | **ok** | 524 | 0.91 (+0.42…+1.28) | +63.1 % | +12.4 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 90 | 2.73 | -0.3 % |
| live | borttagen | 15 | 3.64 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 635 | 2.62 | +8.3 % |
| spel | borttagen | 122 | 3.22 | -10.9 % |
| spel | flyttad linje (för oss) | 51 | 4.87 | +2.3 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1820 | 0.89 | +0.6 % |
| skugga | borttagen | 490 | 1.72 | -1.4 % |
| skugga | flyttad linje (för oss) | 330 | 5.17 | +13.0 % |
| skugga | flyttad linje (mot oss) | 79 | -4.92 | -10.9 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 343 | -0.18 | -0.4 % |
| modelltest | borttagen | 176 | 0.06 | -4.6 % |
| modelltest | flyttad linje (för oss) | 114 | 4.35 | +14.9 % |
| modelltest | flyttad linje (mot oss) | 53 | -6.41 | -29.3 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0267…+0.0438 | 0.84 (+0.06…+1.70) | 19 | -20.0 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0338…+0.0108 | 3.65 (+2.33…+4.24) | 4 | +107.8 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.1019 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0127…+0.0468 | -0.46 (-0.87…+0.13) | 20 | +16.8 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0433…+0.0801 | -0.23 (-1.88…+1.31) | 5 | -20.8 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0057…+0.0990 | -0.87 (-1.58…+0.32) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0204…+0.0638 | -0.35 (-1.35…+0.71) | 9 | +13.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0022…+0.0678 | -0.34 (-0.77…+0.08) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0206…+0.0987 | 3.01 (+1.67…+4.67) | 17 | -20.5 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0009…+0.0625 | -0.11 (-0.80…+0.94) | 24 | +14.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.692, ra 0.842, points 0.970, threes 0.979, pra 0.980, rebounds 0.982, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 465 | 0.2471 | 0.2470 | 0.2803 | -0.0010…+0.0017 |
| p_modell_min | 465 | 0.2882 | 0.2470 | 0.2803 | +0.0237…+0.0580 |
| p_faktorer | 443 | 0.2472 | 0.2465 | 0.2821 | -0.0015…+0.0031 |
| p_faktorer_ra | 443 | 0.2747 | 0.2465 | 0.2821 | +0.0125…+0.0455 |
| p_betyg | 371 | 0.2456 | 0.2451 | 0.2734 | -0.0020…+0.0037 |
| p_betyg_ra | 371 | 0.2793 | 0.2451 | 0.2734 | +0.0168…+0.0553 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 60 | +7.7 % | 3.18 |
| 2.00–2.50 | 56 | -5.5 % | 2.56 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
