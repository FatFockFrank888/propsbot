# NBA – utvärdering på framåtriktad data (2026-12-31T03:39:10+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 127 | 127 | 107 | 47 | 123 | -0.3 % | +1.5 % | 6.8 | 2.91 (+2.28…+3.54) | 2.87 | 0.86 | +83.5 % | 2.20 | – |
| spel | 1086 | 1086 | 376 | 57 | 1043 | +5.9 % | +4.6 % | 16.7 | 2.49 (+2.24…+2.76) | 2.40 | 0.85 | +77.8 % | 2.13 | – |
| skugga | 3395 | 3395 | 414 | 57 | 3219 | +1.3 % | +1.3 % | 49.8 | 1.17 (+1.00…+1.34) | 0.97 | 0.81 | +69.4 % | 1.81 | – |
| modelltest | 1316 | 1316 | 185 | 27 | 1224 | +3.9 % | +3.8 % | 38.5 | -0.16 (-0.47…+0.22) | -0.21 | 0.81 | +44.7 % | 1.48 | 0.2754 / 0.2452 (726) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 744 | 1.36 (+0.80…+1.43) | +69.8 % | -0.8 % |
| blocks | **ok** | 137 | 4.45 (+3.49…+5.51) | +92.7 % | +14.4 % |
| pa | **osäker** | 153 | 1.17 (-0.05…+1.25) | +67.3 % | +8.4 % |
| points | **ok** | 1306 | 1.45 (+0.92…+1.46) | +71.2 % | +0.7 % |
| pr | **ok** | 267 | 1.66 (+0.91…+1.95) | +74.5 % | +3.3 % |
| pra | **ok** | 109 | 1.42 (+0.75…+2.12) | +71.3 % | -12.7 % |
| ra | **ok** | 299 | 0.98 (+0.31…+1.20) | +69.1 % | +2.9 % |
| rebounds | **ok** | 839 | 1.12 (+0.84…+1.45) | +71.6 % | -4.2 % |
| steals | **ok** | 229 | 4.53 (+3.60…+5.78) | +93.0 % | +16.4 % |
| threes | **ok** | 525 | 0.91 (+0.42…+1.27) | +63.1 % | +12.4 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 91 | 2.72 | -1.4 % |
| live | borttagen | 16 | 3.84 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 638 | 2.61 | +8.3 % |
| spel | borttagen | 124 | 3.27 | -10.0 % |
| spel | flyttad linje (för oss) | 51 | 4.87 | +2.3 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1840 | 0.89 | +0.6 % |
| skugga | borttagen | 493 | 1.72 | -0.6 % |
| skugga | flyttad linje (för oss) | 331 | 5.10 | +13.0 % |
| skugga | flyttad linje (mot oss) | 81 | -4.91 | -10.9 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 359 | -0.29 | -0.8 % |
| modelltest | borttagen | 178 | 0.04 | -4.0 % |
| modelltest | flyttad linje (för oss) | 114 | 4.35 | +14.9 % |
| modelltest | flyttad linje (mot oss) | 54 | -6.41 | -29.3 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0276…+0.0446 | 0.84 (+0.07…+1.64) | 19 | -20.0 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0338…+0.0110 | 3.65 (+2.38…+4.28) | 4 | +107.8 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0948 | -1.44 (-2.11…-0.88) | 1 | +110.0 % |
| points | **degraded** | 0.2612 / 0.2412 (166) | -0.0095…+0.0482 | -0.46 (-0.87…+0.09) | 20 | +16.8 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0442…+0.0799 | -0.23 (-2.00…+1.31) | 5 | -20.8 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0054…+0.0990 | -0.87 (-1.58…+0.29) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0195…+0.0637 | -0.35 (-1.35…+0.71) | 9 | +13.7 % |
| rebounds | **degraded** | 0.2838 / 0.2496 (108) | +0.0058…+0.0707 | -0.51 (-0.99…+0.02) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0184…+0.1039 | 3.01 (+1.68…+4.74) | 18 | -24.9 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0017…+0.0622 | -0.11 (-0.81…+0.84) | 24 | +14.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.676, ra 0.842, points 0.969, threes 0.978, pra 0.980, rebounds 0.996, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 471 | 0.2473 | 0.2472 | 0.2813 | -0.0011…+0.0016 |
| p_modell_min | 471 | 0.2892 | 0.2472 | 0.2813 | +0.0252…+0.0596 |
| p_faktorer | 449 | 0.2474 | 0.2467 | 0.2832 | -0.0015…+0.0031 |
| p_faktorer_ra | 449 | 0.2757 | 0.2467 | 0.2832 | +0.0133…+0.0468 |
| p_betyg | 377 | 0.2459 | 0.2454 | 0.2748 | -0.0020…+0.0036 |
| p_betyg_ra | 377 | 0.2797 | 0.2454 | 0.2748 | +0.0160…+0.0542 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 60 | +7.7 % | 3.22 |
| 2.00–2.50 | 57 | -7.2 % | 2.56 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
