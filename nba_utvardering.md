# NBA – utvärdering på framåtriktad data (2026-12-31T00:23:58+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 126 | 126 | 106 | 47 | 122 | +0.5 % | +2.4 % | 6.8 | 2.95 (+2.31…+3.60) | 2.95 | 0.86 | +83.9 % | 2.24 | – |
| spel | 1085 | 1085 | 376 | 57 | 1040 | +5.8 % | +4.6 % | 16.7 | 2.50 (+2.25…+2.77) | 2.42 | 0.85 | +77.9 % | 2.14 | – |
| skugga | 3387 | 3387 | 414 | 57 | 3210 | +1.2 % | +1.1 % | 49.8 | 1.19 (+1.02…+1.37) | 0.99 | 0.81 | +69.5 % | 1.81 | – |
| modelltest | 1313 | 1313 | 185 | 27 | 1218 | +4.0 % | +3.9 % | 38.5 | -0.11 (-0.43…+0.27) | -0.17 | 0.81 | +45.1 % | 1.57 | 0.2747 / 0.2451 (720) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 744 | 1.37 (+0.82…+1.46) | +70.0 % | -0.7 % |
| blocks | **ok** | 137 | 4.69 (+3.97…+5.71) | +94.7 % | +12.7 % |
| pa | **osäker** | 153 | 1.16 (-0.08…+1.22) | +67.1 % | +8.4 % |
| points | **ok** | 1305 | 1.45 (+0.91…+1.46) | +71.2 % | +0.5 % |
| pr | **ok** | 267 | 1.66 (+0.91…+1.93) | +74.5 % | +3.3 % |
| pra | **ok** | 106 | 1.44 (+0.80…+2.24) | +71.2 % | -12.7 % |
| ra | **ok** | 299 | 1.00 (+0.34…+1.25) | +69.5 % | +2.9 % |
| rebounds | **ok** | 836 | 1.13 (+0.85…+1.45) | +71.5 % | -4.3 % |
| steals | **ok** | 227 | 4.62 (+3.76…+5.86) | +93.3 % | +17.4 % |
| threes | **ok** | 524 | 0.92 (+0.45…+1.26) | +63.1 % | +12.4 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 89 | 2.81 | -0.3 % |
| live | borttagen | 15 | 3.64 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 631 | 2.64 | +8.3 % |
| spel | borttagen | 122 | 3.22 | -10.9 % |
| spel | flyttad linje (för oss) | 51 | 4.87 | +2.3 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1802 | 0.90 | +0.6 % |
| skugga | borttagen | 485 | 1.72 | -1.4 % |
| skugga | flyttad linje (för oss) | 330 | 5.17 | +13.0 % |
| skugga | flyttad linje (mot oss) | 79 | -4.92 | -10.9 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 335 | -0.16 | -0.4 % |
| modelltest | borttagen | 173 | 0.09 | -4.6 % |
| modelltest | flyttad linje (för oss) | 114 | 4.35 | +14.9 % |
| modelltest | flyttad linje (mot oss) | 53 | -6.41 | -29.3 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0267…+0.0438 | 0.84 (+0.06…+1.70) | 19 | -20.0 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0338…+0.0108 | 3.65 (+2.33…+4.24) | 4 | +107.8 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0090…+0.0465 | -0.46 (-0.88…+0.14) | 20 | +16.8 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0432…+0.0790 | -0.23 (-1.97…+1.34) | 5 | -20.8 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0040…+0.1017 | -0.87 (-1.59…+0.30) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0220…+0.0652 | -0.35 (-1.32…+0.68) | 9 | +13.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0021…+0.0671 | -0.30 (-0.73…+0.16) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0187…+0.1015 | 3.01 (+1.65…+4.74) | 17 | -20.5 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0038…+0.0625 | -0.11 (-0.79…+0.90) | 24 | +14.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.692, ra 0.863, points 0.978, threes 0.978, rebounds 0.981, pra 0.982, pr 1.000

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
| 2.00–2.50 | 56 | -5.5 % | 2.69 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
