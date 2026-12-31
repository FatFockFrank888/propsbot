# NBA – utvärdering på framåtriktad data (2026-12-31T02:08:17+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 127 | 127 | 107 | 47 | 122 | +0.5 % | +2.4 % | 6.8 | 2.88 (+2.23…+3.53) | 2.87 | 0.87 | +83.3 % | 2.21 | – |
| spel | 1085 | 1085 | 376 | 57 | 1040 | +5.8 % | +4.6 % | 16.7 | 2.49 (+2.24…+2.75) | 2.40 | 0.85 | +77.8 % | 2.12 | – |
| skugga | 3392 | 3392 | 414 | 57 | 3210 | +1.2 % | +1.1 % | 49.8 | 1.18 (+1.01…+1.35) | 0.98 | 0.81 | +69.4 % | 1.81 | – |
| modelltest | 1315 | 1315 | 185 | 27 | 1218 | +4.0 % | +3.9 % | 38.5 | -0.15 (-0.46…+0.24) | -0.21 | 0.81 | +44.8 % | 1.52 | 0.2747 / 0.2451 (720) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 744 | 1.35 (+0.80…+1.44) | +69.7 % | -0.7 % |
| blocks | **ok** | 137 | 4.45 (+3.49…+5.56) | +92.7 % | +12.7 % |
| pa | **osäker** | 153 | 1.17 (-0.05…+1.26) | +67.3 % | +8.4 % |
| points | **ok** | 1306 | 1.45 (+0.92…+1.45) | +71.1 % | +0.5 % |
| pr | **ok** | 267 | 1.66 (+0.91…+1.93) | +74.5 % | +3.3 % |
| pra | **ok** | 108 | 1.41 (+0.73…+2.16) | +71.0 % | -12.7 % |
| ra | **ok** | 299 | 1.00 (+0.32…+1.26) | +69.4 % | +2.9 % |
| rebounds | **ok** | 837 | 1.13 (+0.86…+1.46) | +71.6 % | -4.3 % |
| steals | **ok** | 229 | 4.61 (+3.79…+5.86) | +93.3 % | +17.4 % |
| threes | **ok** | 524 | 0.90 (+0.43…+1.26) | +63.0 % | +12.4 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 91 | 2.72 | -0.3 % |
| live | borttagen | 15 | 3.64 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 637 | 2.61 | +8.3 % |
| spel | borttagen | 122 | 3.22 | -10.9 % |
| spel | flyttad linje (för oss) | 51 | 4.87 | +2.3 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1835 | 0.89 | +0.6 % |
| skugga | borttagen | 491 | 1.72 | -1.4 % |
| skugga | flyttad linje (för oss) | 330 | 5.17 | +13.0 % |
| skugga | flyttad linje (mot oss) | 80 | -4.88 | -10.9 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 354 | -0.26 | -0.4 % |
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
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0443…+0.0799 | -0.23 (-1.93…+1.33) | 5 | -20.8 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0043…+0.0983 | -0.87 (-1.57…+0.38) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0218…+0.0649 | -0.35 (-1.36…+0.70) | 9 | +13.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0013…+0.0690 | -0.45 (-0.88…+0.03) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0174…+0.1049 | 3.01 (+1.61…+4.73) | 17 | -20.5 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0016…+0.0627 | -0.11 (-0.80…+0.94) | 24 | +14.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.692, ra 0.844, points 0.970, pra 0.983, threes 0.983, rebounds 0.986, pr 1.000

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
| 1.60–2.00 | 60 | +7.7 % | 3.16 |
| 2.00–2.50 | 56 | -5.5 % | 2.56 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
