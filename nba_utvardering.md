# NBA – utvärdering på framåtriktad data (2027-01-02T05:32:45+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 133 | 133 | 112 | 49 | 129 | -0.7 % | +0.7 % | 6.8 | 2.86 (+2.21…+3.49) | 2.81 | 0.86 | +83.5 % | 2.23 | – |
| spel | 1112 | 1112 | 390 | 59 | 1072 | +5.9 % | +4.6 % | 16.7 | 2.49 (+2.25…+2.75) | 2.40 | 0.85 | +77.8 % | 2.14 | – |
| skugga | 3526 | 3526 | 431 | 60 | 3375 | +1.8 % | +1.8 % | 49.8 | 1.19 (+1.02…+1.37) | 0.98 | 0.80 | +69.5 % | 1.82 | – |
| modelltest | 1316 | 1316 | 185 | 27 | 1251 | +3.4 % | +3.3 % | 38.5 | -0.16 (-0.47…+0.21) | -0.21 | 0.81 | +44.7 % | 1.48 | 0.2751 / 0.2455 (753) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 779 | 1.36 (+0.81…+1.42) | +69.5 % | -0.0 % |
| blocks | **ok** | 145 | 4.48 (+3.58…+5.58) | +93.0 % | +15.0 % |
| pa | **osäker** | 156 | 1.08 (-0.20…+1.11) | +66.5 % | +8.2 % |
| points | **ok** | 1328 | 1.47 (+0.94…+1.47) | +71.5 % | +0.9 % |
| pr | **ok** | 277 | 1.69 (+0.99…+1.94) | +74.0 % | +3.5 % |
| pra | **ok** | 113 | 1.33 (+0.63…+2.04) | +70.0 % | -9.5 % |
| ra | **ok** | 308 | 1.00 (+0.29…+1.21) | +69.5 % | +1.3 % |
| rebounds | **ok** | 864 | 1.17 (+0.89…+1.48) | +72.1 % | -3.5 % |
| steals | **ok** | 245 | 4.30 (+3.33…+5.52) | +91.7 % | +16.2 % |
| threes | **ok** | 556 | 0.92 (+0.44…+1.26) | +63.0 % | +12.3 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 97 | 2.66 | -1.9 % |
| live | borttagen | 16 | 3.84 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 661 | 2.59 | +8.4 % |
| spel | borttagen | 125 | 3.23 | -10.9 % |
| spel | flyttad linje (för oss) | 53 | 5.03 | +1.8 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1898 | 0.91 | +1.2 % |
| skugga | borttagen | 515 | 1.74 | -0.9 % |
| skugga | flyttad linje (för oss) | 338 | 5.10 | +12.1 % |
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
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0430…+0.0800 | -0.23 (-1.88…+1.24) | 6 | -2.5 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0040…+0.1012 | -0.87 (-1.56…+0.30) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0226…+0.0657 | -0.35 (-1.34…+0.73) | 9 | +13.7 % |
| rebounds | **degraded** | 0.2800 / 0.2499 (135) | +0.0076…+0.0580 | -0.51 (-0.95…-0.01) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0177…+0.1062 | 3.01 (+1.62…+4.79) | 20 | -24.1 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0019…+0.0635 | -0.11 (-0.83…+0.89) | 25 | +10.1 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.692, ra 0.856, points 0.969, threes 0.981, pra 0.984, rebounds 0.991, pr 1.000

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
| 1.60–2.00 | 63 | +11.2 % | 3.17 |
| 2.00–2.50 | 59 | -10.3 % | 2.54 |
| 2.50–3.00 | 7 | -27.1 % | 2.82 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
