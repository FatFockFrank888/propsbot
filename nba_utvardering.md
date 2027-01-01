# NBA – utvärdering på framåtriktad data (2027-01-01T02:41:26+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 128 | 128 | 108 | 48 | 125 | -0.4 % | +1.1 % | 6.8 | 2.87 (+2.20…+3.52) | 2.82 | 0.86 | +82.8 % | 2.18 | – |
| spel | 1100 | 1100 | 384 | 58 | 1056 | +6.0 % | +4.8 % | 16.7 | 2.49 (+2.25…+2.75) | 2.39 | 0.85 | +77.6 % | 2.12 | – |
| skugga | 3454 | 3454 | 423 | 58 | 3306 | +1.5 % | +1.4 % | 49.8 | 1.18 (+1.02…+1.36) | 0.98 | 0.80 | +69.5 % | 1.80 | – |
| modelltest | 1316 | 1316 | 185 | 27 | 1251 | +3.4 % | +3.3 % | 38.5 | -0.16 (-0.47…+0.21) | -0.21 | 0.81 | +44.7 % | 1.48 | 0.2751 / 0.2455 (753) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 759 | 1.34 (+0.79…+1.44) | +69.6 % | +0.1 % |
| blocks | **ok** | 142 | 4.49 (+3.52…+5.57) | +92.9 % | +13.3 % |
| pa | **osäker** | 154 | 1.12 (-0.11…+1.20) | +66.9 % | +9.1 % |
| points | **ok** | 1318 | 1.47 (+0.92…+1.48) | +71.4 % | +0.8 % |
| pr | **ok** | 272 | 1.69 (+0.95…+1.93) | +73.9 % | +3.6 % |
| pra | **ok** | 111 | 1.39 (+0.71…+2.09) | +70.6 % | -10.6 % |
| ra | **ok** | 303 | 0.99 (+0.31…+1.22) | +69.4 % | +1.7 % |
| rebounds | **ok** | 851 | 1.14 (+0.87…+1.48) | +71.9 % | -4.0 % |
| steals | **ok** | 233 | 4.49 (+3.58…+5.70) | +92.6 % | +16.3 % |
| threes | **ok** | 539 | 0.89 (+0.42…+1.24) | +62.7 % | +12.2 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 92 | 2.66 | -1.5 % |
| live | borttagen | 16 | 3.84 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 650 | 2.60 | +8.7 % |
| spel | borttagen | 125 | 3.23 | -10.9 % |
| spel | flyttad linje (för oss) | 52 | 4.98 | +2.3 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1870 | 0.90 | +1.0 % |
| skugga | borttagen | 502 | 1.72 | -1.2 % |
| skugga | flyttad linje (för oss) | 335 | 5.15 | +12.7 % |
| skugga | flyttad linje (mot oss) | 83 | -4.88 | -8.0 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 359 | -0.29 | -1.4 % |
| modelltest | borttagen | 178 | 0.04 | -6.2 % |
| modelltest | flyttad linje (för oss) | 114 | 4.35 | +14.9 % |
| modelltest | flyttad linje (mot oss) | 54 | -6.41 | -29.3 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0273…+0.0449 | 0.84 (+0.06…+1.67) | 19 | -20.0 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0317…+0.0109 | 3.65 (+2.38…+4.28) | 5 | +66.2 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.1019 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0106…+0.0468 | -0.46 (-0.87…+0.12) | 21 | +20.5 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0437…+0.0797 | -0.23 (-2.00…+1.31) | 5 | -20.8 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0040…+0.0997 | -0.87 (-1.56…+0.31) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0225…+0.0649 | -0.35 (-1.35…+0.69) | 9 | +13.7 % |
| rebounds | **degraded** | 0.2800 / 0.2499 (135) | +0.0069…+0.0610 | -0.51 (-0.97…-0.00) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0189…+0.1013 | 3.01 (+1.63…+4.71) | 18 | -24.9 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0011…+0.0625 | -0.11 (-0.81…+0.96) | 24 | +14.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.701, ra 0.840, points 0.967, threes 0.979, pra 0.979, rebounds 0.993, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 498 | 0.2475 | 0.2474 | 0.2804 | -0.0010…+0.0015 |
| p_modell_min | 498 | 0.2877 | 0.2474 | 0.2804 | +0.0235…+0.0568 |
| p_faktorer | 476 | 0.2476 | 0.2470 | 0.2822 | -0.0015…+0.0030 |
| p_faktorer_ra | 476 | 0.2751 | 0.2470 | 0.2822 | +0.0135…+0.0448 |
| p_betyg | 404 | 0.2463 | 0.2458 | 0.2742 | -0.0018…+0.0033 |
| p_betyg_ra | 404 | 0.2797 | 0.2458 | 0.2742 | +0.0172…+0.0530 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 61 | +9.1 % | 3.13 |
| 2.00–2.50 | 58 | -8.8 % | 2.56 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
