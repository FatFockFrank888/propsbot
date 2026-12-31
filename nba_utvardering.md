# NBA – utvärdering på framåtriktad data (2026-12-31T20:06:22+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 128 | 128 | 108 | 48 | 125 | -0.4 % | +1.1 % | 6.8 | 2.91 (+2.28…+3.54) | 2.87 | 0.86 | +83.5 % | 2.20 | – |
| spel | 1097 | 1097 | 383 | 58 | 1051 | +5.8 % | +4.5 % | 16.7 | 2.50 (+2.26…+2.75) | 2.41 | 0.85 | +77.9 % | 2.13 | – |
| skugga | 3431 | 3431 | 423 | 58 | 3270 | +1.4 % | +1.4 % | 49.8 | 1.17 (+1.01…+1.35) | 0.97 | 0.81 | +69.5 % | 1.81 | – |
| modelltest | 1316 | 1316 | 185 | 27 | 1251 | +3.4 % | +3.3 % | 38.5 | -0.16 (-0.47…+0.23) | -0.21 | 0.81 | +44.7 % | 1.48 | 0.2751 / 0.2455 (753) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 758 | 1.36 (+0.80…+1.46) | +69.8 % | -0.5 % |
| blocks | **ok** | 141 | 4.47 (+3.52…+5.59) | +92.8 % | +11.0 % |
| pa | **osäker** | 153 | 1.17 (-0.05…+1.26) | +67.3 % | +9.1 % |
| points | **ok** | 1316 | 1.45 (+0.91…+1.46) | +71.3 % | +0.9 % |
| pr | **ok** | 272 | 1.65 (+0.90…+1.92) | +74.3 % | +3.3 % |
| pra | **ok** | 109 | 1.42 (+0.76…+2.14) | +71.3 % | -9.8 % |
| ra | **ok** | 302 | 0.98 (+0.29…+1.20) | +69.2 % | +2.2 % |
| rebounds | **ok** | 845 | 1.13 (+0.88…+1.45) | +71.7 % | -4.1 % |
| steals | **ok** | 230 | 4.53 (+3.63…+5.79) | +93.0 % | +16.8 % |
| threes | **ok** | 530 | 0.90 (+0.43…+1.25) | +63.0 % | +12.3 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 91 | 2.72 | -1.5 % |
| live | borttagen | 16 | 3.84 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 641 | 2.62 | +8.4 % |
| spel | borttagen | 124 | 3.27 | -10.9 % |
| spel | flyttad linje (för oss) | 51 | 4.87 | +2.3 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1850 | 0.89 | +0.7 % |
| skugga | borttagen | 498 | 1.71 | -0.4 % |
| skugga | flyttad linje (för oss) | 332 | 5.09 | +13.1 % |
| skugga | flyttad linje (mot oss) | 81 | -4.91 | -8.0 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 359 | -0.29 | -1.4 % |
| modelltest | borttagen | 178 | 0.04 | -6.2 % |
| modelltest | flyttad linje (för oss) | 114 | 4.35 | +14.9 % |
| modelltest | flyttad linje (mot oss) | 54 | -6.41 | -29.3 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0282…+0.0433 | 0.84 (+0.07…+1.64) | 19 | -20.0 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0338…+0.0108 | 3.65 (+2.38…+4.28) | 5 | +66.2 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **degraded** | 0.2612 / 0.2412 (166) | -0.0127…+0.0468 | -0.46 (-0.88…+0.11) | 21 | +20.5 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0424…+0.0798 | -0.23 (-1.98…+1.33) | 5 | -20.8 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0058…+0.0983 | -0.87 (-1.57…+0.33) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0230…+0.0652 | -0.35 (-1.34…+0.70) | 9 | +13.7 % |
| rebounds | **degraded** | 0.2800 / 0.2499 (135) | +0.0071…+0.0610 | -0.51 (-0.99…+0.02) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0189…+0.1013 | 3.01 (+1.66…+4.71) | 18 | -24.9 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0011…+0.0624 | -0.11 (-0.82…+0.93) | 24 | +14.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.694, ra 0.841, points 0.964, pra 0.979, threes 0.980, rebounds 0.993, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 498 | 0.2475 | 0.2474 | 0.2804 | -0.0010…+0.0016 |
| p_modell_min | 498 | 0.2877 | 0.2474 | 0.2804 | +0.0240…+0.0558 |
| p_faktorer | 476 | 0.2476 | 0.2470 | 0.2822 | -0.0015…+0.0029 |
| p_faktorer_ra | 476 | 0.2751 | 0.2470 | 0.2822 | +0.0124…+0.0446 |
| p_betyg | 404 | 0.2463 | 0.2458 | 0.2742 | -0.0018…+0.0034 |
| p_betyg_ra | 404 | 0.2797 | 0.2458 | 0.2742 | +0.0173…+0.0526 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 61 | +9.1 % | 3.22 |
| 2.00–2.50 | 58 | -8.8 % | 2.56 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
