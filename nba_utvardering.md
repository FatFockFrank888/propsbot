# NBA – utvärdering på framåtriktad data (2027-01-02T19:46:41+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 134 | 134 | 113 | 50 | 131 | -0.4 % | +2.2 % | 6.8 | 2.86 (+2.21…+3.49) | 2.81 | 0.86 | +83.5 % | 2.23 | – |
| spel | 1119 | 1119 | 395 | 60 | 1075 | +5.8 % | +4.4 % | 16.7 | 2.49 (+2.25…+2.75) | 2.40 | 0.85 | +77.8 % | 2.14 | – |
| skugga | 3569 | 3569 | 439 | 60 | 3388 | +1.8 % | +1.8 % | 49.8 | 1.19 (+1.03…+1.36) | 0.98 | 0.80 | +69.5 % | 1.82 | – |
| modelltest | 1316 | 1316 | 185 | 27 | 1251 | +3.4 % | +3.3 % | 38.5 | -0.16 (-0.47…+0.20) | -0.21 | 0.81 | +44.7 % | 1.48 | 0.2751 / 0.2455 (753) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 785 | 1.36 (+0.82…+1.43) | +69.5 % | +0.3 % |
| blocks | **ok** | 148 | 4.48 (+3.57…+5.53) | +93.0 % | +14.2 % |
| pa | **osäker** | 160 | 1.08 (-0.16…+1.13) | +66.5 % | +8.2 % |
| points | **ok** | 1339 | 1.48 (+0.93…+1.49) | +71.5 % | +0.6 % |
| pr | **ok** | 281 | 1.69 (+1.00…+1.93) | +74.0 % | +3.4 % |
| pra | **ok** | 114 | 1.33 (+0.62…+2.01) | +70.0 % | -9.5 % |
| ra | **ok** | 310 | 1.00 (+0.31…+1.22) | +69.6 % | +2.3 % |
| rebounds | **ok** | 877 | 1.17 (+0.88…+1.49) | +72.1 % | -3.4 % |
| steals | **ok** | 249 | 4.30 (+3.36…+5.50) | +91.7 % | +16.6 % |
| threes | **ok** | 559 | 0.92 (+0.43…+1.25) | +63.1 % | +11.8 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 97 | 2.66 | -1.5 % |
| live | borttagen | 16 | 3.84 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 661 | 2.59 | +8.3 % |
| spel | borttagen | 125 | 3.23 | -10.9 % |
| spel | flyttad linje (för oss) | 53 | 5.03 | +1.8 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1903 | 0.91 | +1.3 % |
| skugga | borttagen | 516 | 1.74 | -0.9 % |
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
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0271…+0.0442 | 0.84 (+0.08…+1.64) | 19 | -20.0 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0317…+0.0109 | 3.65 (+2.33…+4.24) | 5 | +66.2 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0948 | -1.44 (-2.11…-0.88) | 1 | +110.0 % |
| points | **degraded** | 0.2612 / 0.2412 (166) | -0.0106…+0.0477 | -0.46 (-0.88…+0.12) | 22 | +15.0 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0427…+0.0801 | -0.23 (-1.85…+1.28) | 6 | -2.5 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0041…+0.0996 | -0.87 (-1.59…+0.30) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0234…+0.0631 | -0.35 (-1.36…+0.72) | 10 | +26.3 % |
| rebounds | **degraded** | 0.2800 / 0.2499 (135) | +0.0074…+0.0590 | -0.51 (-0.96…-0.01) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0177…+0.1062 | 3.01 (+1.63…+4.75) | 20 | -24.1 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0034…+0.0624 | -0.11 (-0.84…+0.91) | 25 | +10.1 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.687, ra 0.838, points 0.965, threes 0.978, pra 0.986, rebounds 0.994, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 498 | 0.2475 | 0.2474 | 0.2804 | -0.0010…+0.0015 |
| p_modell_min | 498 | 0.2877 | 0.2474 | 0.2804 | +0.0239…+0.0563 |
| p_faktorer | 476 | 0.2476 | 0.2470 | 0.2822 | -0.0015…+0.0030 |
| p_faktorer_ra | 476 | 0.2751 | 0.2470 | 0.2822 | +0.0135…+0.0448 |
| p_betyg | 404 | 0.2463 | 0.2458 | 0.2742 | -0.0018…+0.0035 |
| p_betyg_ra | 404 | 0.2797 | 0.2458 | 0.2742 | +0.0170…+0.0527 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 64 | +9.5 % | 3.17 |
| 2.00–2.50 | 60 | -7.8 % | 2.54 |
| 2.50–3.00 | 7 | -27.1 % | 2.82 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
