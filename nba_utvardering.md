# NBA – utvärdering på framåtriktad data (2027-01-02T00:55:47+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 133 | 133 | 112 | 49 | 126 | +0.3 % | +2.4 % | 6.8 | 2.88 (+2.22…+3.53) | 2.84 | 0.86 | +83.1 % | 2.18 | – |
| spel | 1112 | 1112 | 390 | 59 | 1063 | +6.3 % | +4.9 % | 16.7 | 2.51 (+2.27…+2.77) | 2.42 | 0.85 | +77.7 % | 2.14 | – |
| skugga | 3510 | 3510 | 429 | 59 | 3325 | +1.6 % | +1.6 % | 49.8 | 1.19 (+1.02…+1.37) | 0.98 | 0.80 | +69.5 % | 1.82 | – |
| modelltest | 1316 | 1316 | 185 | 27 | 1251 | +3.4 % | +3.3 % | 38.5 | -0.16 (-0.47…+0.21) | -0.21 | 0.81 | +44.7 % | 1.48 | 0.2751 / 0.2455 (753) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 777 | 1.35 (+0.79…+1.44) | +69.5 % | +0.2 % |
| blocks | **ok** | 144 | 4.49 (+3.54…+5.57) | +92.9 % | +13.5 % |
| pa | **osäker** | 156 | 1.12 (-0.15…+1.21) | +66.9 % | +8.3 % |
| points | **ok** | 1328 | 1.47 (+0.92…+1.48) | +71.4 % | +0.9 % |
| pr | **ok** | 277 | 1.68 (+0.97…+1.91) | +74.0 % | +3.9 % |
| pra | **ok** | 112 | 1.39 (+0.71…+2.10) | +70.6 % | -9.5 % |
| ra | **ok** | 307 | 1.01 (+0.31…+1.22) | +69.5 % | +2.0 % |
| rebounds | **ok** | 858 | 1.15 (+0.87…+1.48) | +72.0 % | -3.7 % |
| steals | **ok** | 244 | 4.54 (+3.64…+5.73) | +92.8 % | +15.9 % |
| threes | **ok** | 552 | 0.91 (+0.43…+1.26) | +62.9 % | +12.5 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 94 | 2.69 | -0.5 % |
| live | borttagen | 16 | 3.84 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 654 | 2.62 | +9.0 % |
| spel | borttagen | 125 | 3.23 | -10.9 % |
| spel | flyttad linje (för oss) | 53 | 5.03 | +3.9 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1881 | 0.91 | +1.2 % |
| skugga | borttagen | 509 | 1.72 | -1.0 % |
| skugga | flyttad linje (för oss) | 337 | 5.11 | +12.5 % |
| skugga | flyttad linje (mot oss) | 83 | -4.88 | -7.6 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 359 | -0.29 | -1.4 % |
| modelltest | borttagen | 178 | 0.04 | -6.2 % |
| modelltest | flyttad linje (för oss) | 114 | 4.35 | +14.9 % |
| modelltest | flyttad linje (mot oss) | 54 | -6.41 | -29.3 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0267…+0.0438 | 0.84 (+0.06…+1.67) | 19 | -20.0 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0338…+0.0108 | 3.65 (+2.38…+4.28) | 5 | +66.2 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0948 | -1.44 (-2.11…-0.88) | 1 | +110.0 % |
| points | **degraded** | 0.2612 / 0.2412 (166) | -0.0106…+0.0477 | -0.46 (-0.86…+0.12) | 21 | +20.5 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0427…+0.0800 | -0.23 (-1.88…+1.30) | 6 | -2.5 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0058…+0.0984 | -0.87 (-1.57…+0.38) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0237…+0.0652 | -0.35 (-1.34…+0.70) | 9 | +13.7 % |
| rebounds | **degraded** | 0.2800 / 0.2499 (135) | +0.0071…+0.0609 | -0.51 (-0.99…+0.00) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0189…+0.1013 | 3.01 (+1.61…+4.60) | 18 | -24.9 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0017…+0.0622 | -0.11 (-0.79…+0.85) | 24 | +14.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.692, ra 0.841, points 0.969, pra 0.978, threes 0.979, rebounds 0.994, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 498 | 0.2475 | 0.2474 | 0.2804 | -0.0010…+0.0016 |
| p_modell_min | 498 | 0.2877 | 0.2474 | 0.2804 | +0.0237…+0.0562 |
| p_faktorer | 476 | 0.2476 | 0.2470 | 0.2822 | -0.0015…+0.0029 |
| p_faktorer_ra | 476 | 0.2751 | 0.2470 | 0.2822 | +0.0134…+0.0438 |
| p_betyg | 404 | 0.2463 | 0.2458 | 0.2742 | -0.0019…+0.0034 |
| p_betyg_ra | 404 | 0.2797 | 0.2458 | 0.2742 | +0.0167…+0.0525 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 62 | +10.4 % | 3.16 |
| 2.00–2.50 | 58 | -8.8 % | 2.56 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
