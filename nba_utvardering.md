# NBA – utvärdering på framåtriktad data (2026-12-29T17:37:58+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 119 | 119 | 100 | 46 | 113 | +2.5 % | +4.9 % | 6.8 | 2.94 (+2.22…+3.64) | 2.99 | 0.87 | +82.5 % | 2.15 | – |
| spel | 1059 | 1059 | 370 | 56 | 1018 | +6.2 % | +5.1 % | 16.7 | 2.47 (+2.22…+2.72) | 2.39 | 0.85 | +77.5 % | 2.13 | – |
| skugga | 3305 | 3305 | 408 | 56 | 3143 | +0.8 % | +0.9 % | 49.8 | 1.18 (+1.01…+1.36) | 1.00 | 0.81 | +69.4 % | 1.82 | – |
| modelltest | 1280 | 1280 | 179 | 26 | 1218 | +4.0 % | +3.9 % | 38.5 | -0.12 (-0.41…+0.25) | -0.17 | 0.81 | +44.9 % | 1.57 | 0.2747 / 0.2451 (720) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 727 | 1.36 (+0.82…+1.48) | +70.0 % | -1.0 % |
| blocks | **ok** | 118 | 4.99 (+4.31…+5.94) | +96.5 % | +13.0 % |
| pa | **osäker** | 152 | 1.09 (-0.18…+1.08) | +66.9 % | +7.7 % |
| points | **ok** | 1284 | 1.46 (+0.94…+1.49) | +71.2 % | +0.8 % |
| pr | **ok** | 261 | 1.61 (+0.89…+1.89) | +74.5 % | +2.8 % |
| pra | **ok** | 103 | 1.44 (+0.82…+2.21) | +70.9 % | -14.0 % |
| ra | **ok** | 291 | 0.99 (+0.31…+1.26) | +69.3 % | +3.6 % |
| rebounds | **ok** | 821 | 1.13 (+0.87…+1.47) | +71.5 % | -4.2 % |
| steals | **ok** | 215 | 4.82 (+3.97…+6.21) | +93.0 % | +17.1 % |
| threes | **ok** | 511 | 0.92 (+0.41…+1.28) | +62.9 % | +12.3 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 81 | 2.84 | +4.2 % |
| live | borttagen | 13 | 3.38 | -2.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 609 | 2.61 | +9.3 % |
| spel | borttagen | 118 | 3.14 | -12.7 % |
| spel | flyttad linje (för oss) | 51 | 4.87 | +2.3 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1755 | 0.92 | +0.1 % |
| skugga | borttagen | 463 | 1.65 | -1.6 % |
| skugga | flyttad linje (för oss) | 322 | 5.17 | +12.4 % |
| skugga | flyttad linje (mot oss) | 77 | -4.90 | -11.2 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 330 | -0.16 | -0.4 % |
| modelltest | borttagen | 172 | 0.05 | -4.6 % |
| modelltest | flyttad linje (för oss) | 114 | 4.35 | +14.9 % |
| modelltest | flyttad linje (mot oss) | 53 | -6.41 | -29.3 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0266…+0.0438 | 0.84 (+0.07…+1.64) | 18 | -15.6 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0317…+0.0112 | 3.65 (+2.33…+4.27) | 4 | +107.8 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0931 | -1.44 (-2.11…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0097…+0.0472 | -0.46 (-0.88…+0.12) | 20 | +16.8 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0441…+0.0814 | -0.23 (-1.96…+1.21) | 5 | -20.8 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0037…+0.1015 | -0.87 (-1.59…+0.35) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0244…+0.0645 | -0.35 (-1.38…+0.74) | 8 | +27.9 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0017…+0.0680 | -0.33 (-0.75…+0.12) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0179…+0.1055 | 3.01 (+1.63…+4.72) | 11 | -38.5 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0024…+0.0630 | -0.11 (-0.82…+0.95) | 23 | +19.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.691, ra 0.836, points 0.971, pra 0.981, threes 0.982, rebounds 0.983, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 465 | 0.2471 | 0.2470 | 0.2803 | -0.0011…+0.0017 |
| p_modell_min | 465 | 0.2882 | 0.2470 | 0.2803 | +0.0232…+0.0587 |
| p_faktorer | 443 | 0.2472 | 0.2465 | 0.2821 | -0.0016…+0.0032 |
| p_faktorer_ra | 443 | 0.2747 | 0.2465 | 0.2821 | +0.0123…+0.0459 |
| p_betyg | 371 | 0.2456 | 0.2451 | 0.2734 | -0.0020…+0.0037 |
| p_betyg_ra | 371 | 0.2793 | 0.2451 | 0.2734 | +0.0168…+0.0553 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 54 | +7.1 % | 3.10 |
| 2.00–2.50 | 53 | -0.2 % | 2.76 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
