# NBA – utvärdering på framåtriktad data (2026-12-30T23:06:27+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 126 | 126 | 106 | 47 | 122 | +0.5 % | +2.4 % | 6.8 | 2.96 (+2.27…+3.64) | 2.97 | 0.86 | +83.7 % | 2.24 | – |
| spel | 1082 | 1082 | 376 | 57 | 1040 | +5.8 % | +4.6 % | 16.7 | 2.50 (+2.26…+2.77) | 2.42 | 0.85 | +77.9 % | 2.14 | – |
| skugga | 3375 | 3375 | 414 | 57 | 3210 | +1.2 % | +1.1 % | 49.8 | 1.19 (+1.03…+1.36) | 0.99 | 0.81 | +69.5 % | 1.81 | – |
| modelltest | 1307 | 1307 | 185 | 27 | 1218 | +4.0 % | +3.9 % | 38.5 | -0.12 (-0.43…+0.27) | -0.17 | 0.81 | +44.9 % | 1.57 | 0.2747 / 0.2451 (720) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 742 | 1.38 (+0.83…+1.47) | +70.2 % | -0.7 % |
| blocks | **ok** | 136 | 4.73 (+3.99…+5.76) | +94.7 % | +12.7 % |
| pa | **osäker** | 152 | 1.16 (-0.06…+1.25) | +67.1 % | +8.4 % |
| points | **ok** | 1303 | 1.45 (+0.92…+1.46) | +71.2 % | +0.5 % |
| pr | **ok** | 265 | 1.66 (+0.91…+1.94) | +74.5 % | +3.3 % |
| pra | **ok** | 106 | 1.44 (+0.79…+2.25) | +71.2 % | -12.7 % |
| ra | **ok** | 297 | 1.00 (+0.32…+1.26) | +69.5 % | +2.9 % |
| rebounds | **ok** | 833 | 1.11 (+0.82…+1.44) | +71.4 % | -4.3 % |
| steals | **ok** | 227 | 4.65 (+3.84…+5.89) | +93.2 % | +17.4 % |
| threes | **ok** | 522 | 0.92 (+0.45…+1.28) | +63.1 % | +12.4 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 88 | 2.83 | -0.3 % |
| live | borttagen | 15 | 3.64 | +7.9 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 629 | 2.64 | +8.3 % |
| spel | borttagen | 121 | 3.23 | -10.9 % |
| spel | flyttad linje (för oss) | 51 | 4.87 | +2.3 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1797 | 0.90 | +0.6 % |
| skugga | borttagen | 481 | 1.70 | -1.4 % |
| skugga | flyttad linje (för oss) | 330 | 5.17 | +13.0 % |
| skugga | flyttad linje (mot oss) | 79 | -4.92 | -10.9 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 330 | -0.16 | -0.4 % |
| modelltest | borttagen | 172 | 0.05 | -4.6 % |
| modelltest | flyttad linje (för oss) | 114 | 4.35 | +14.9 % |
| modelltest | flyttad linje (mot oss) | 53 | -6.41 | -29.3 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0266…+0.0438 | 0.84 (+0.08…+1.63) | 19 | -20.0 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0317…+0.0110 | 3.65 (+2.33…+4.24) | 4 | +107.8 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0948 | -1.44 (-2.22…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0091…+0.0459 | -0.46 (-0.89…+0.11) | 20 | +16.8 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0432…+0.0791 | -0.23 (-1.91…+1.35) | 5 | -20.8 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0039…+0.1016 | -0.87 (-1.56…+0.33) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0195…+0.0659 | -0.35 (-1.32…+0.73) | 9 | +13.7 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0023…+0.0673 | -0.33 (-0.76…+0.11) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0176…+0.1002 | 3.01 (+1.66…+4.75) | 17 | -20.5 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0021…+0.0605 | -0.11 (-0.81…+0.92) | 24 | +14.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.687, ra 0.857, points 0.972, pra 0.982, threes 0.983, rebounds 0.984, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 465 | 0.2471 | 0.2470 | 0.2803 | -0.0010…+0.0017 |
| p_modell_min | 465 | 0.2882 | 0.2470 | 0.2803 | +0.0235…+0.0582 |
| p_faktorer | 443 | 0.2472 | 0.2465 | 0.2821 | -0.0016…+0.0032 |
| p_faktorer_ra | 443 | 0.2747 | 0.2465 | 0.2821 | +0.0120…+0.0457 |
| p_betyg | 371 | 0.2456 | 0.2451 | 0.2734 | -0.0021…+0.0036 |
| p_betyg_ra | 371 | 0.2793 | 0.2451 | 0.2734 | +0.0157…+0.0552 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 60 | +7.7 % | 3.18 |
| 2.00–2.50 | 56 | -5.5 % | 2.71 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
