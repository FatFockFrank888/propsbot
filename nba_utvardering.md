# NBA – utvärdering på framåtriktad data (2026-12-30T00:26:34+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 121 | 121 | 102 | 46 | 113 | +2.5 % | +4.9 % | 6.8 | 2.94 (+2.23…+3.64) | 2.98 | 0.86 | +82.9 % | 2.16 | – |
| spel | 1069 | 1069 | 372 | 56 | 1018 | +6.2 % | +5.1 % | 16.7 | 2.48 (+2.24…+2.73) | 2.40 | 0.85 | +77.5 % | 2.14 | – |
| skugga | 3326 | 3326 | 408 | 56 | 3143 | +0.8 % | +0.9 % | 49.8 | 1.19 (+1.03…+1.37) | 1.00 | 0.81 | +69.5 % | 1.82 | – |
| modelltest | 1280 | 1280 | 179 | 26 | 1218 | +4.0 % | +3.9 % | 38.5 | -0.12 (-0.43…+0.27) | -0.17 | 0.81 | +44.9 % | 1.57 | 0.2747 / 0.2451 (720) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 730 | 1.36 (+0.84…+1.48) | +70.1 % | -1.0 % |
| blocks | **ok** | 127 | 4.99 (+4.37…+5.91) | +95.8 % | +13.0 % |
| pa | **osäker** | 152 | 1.09 (-0.15…+1.08) | +66.9 % | +7.7 % |
| points | **ok** | 1292 | 1.47 (+0.93…+1.49) | +71.2 % | +0.8 % |
| pr | **ok** | 262 | 1.65 (+0.89…+1.98) | +74.7 % | +2.8 % |
| pra | **ok** | 104 | 1.44 (+0.83…+2.23) | +71.2 % | -14.0 % |
| ra | **ok** | 293 | 1.00 (+0.31…+1.31) | +69.5 % | +3.6 % |
| rebounds | **ok** | 823 | 1.13 (+0.86…+1.47) | +71.4 % | -4.2 % |
| steals | **ok** | 221 | 4.73 (+3.91…+6.08) | +92.7 % | +17.1 % |
| threes | **ok** | 512 | 0.92 (+0.45…+1.27) | +62.9 % | +12.3 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 83 | 2.84 | +4.2 % |
| live | borttagen | 14 | 3.38 | -2.8 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | flyttad linje (mot oss) | 2 | 3.55 | -100.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 616 | 2.63 | +9.3 % |
| spel | borttagen | 119 | 3.15 | -12.7 % |
| spel | flyttad linje (för oss) | 51 | 4.87 | +2.3 % |
| spel | flyttad linje (mot oss) | 17 | -4.30 | -26.1 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 1766 | 0.92 | +0.1 % |
| skugga | borttagen | 471 | 1.66 | -1.6 % |
| skugga | flyttad linje (för oss) | 324 | 5.18 | +12.4 % |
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
| assists | **shadow** | 0.2453 / 0.2366 (118) | -0.0266…+0.0438 | 0.84 (+0.08…+1.63) | 18 | -15.6 % |
| blocks | **insufficient_data** | 0.2235 / 0.2242 (13) | -0.0360…+0.0112 | 3.65 (+2.33…+4.27) | 4 | +107.8 % |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0090…+0.0948 | -1.44 (-2.11…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0096…+0.0475 | -0.46 (-0.88…+0.12) | 20 | +16.8 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0444…+0.0816 | -0.23 (-1.96…+1.22) | 5 | -20.8 % |
| pra | **degraded** | 0.3036 / 0.2517 (96) | +0.0046…+0.1035 | -0.87 (-1.59…+0.32) | 2 | -100.0 % |
| ra | **shadow** | 0.2618 / 0.2399 (55) | -0.0244…+0.0645 | -0.35 (-1.38…+0.74) | 8 | +27.9 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0018…+0.0684 | -0.33 (-0.76…+0.12) | 21 | -12.4 % |
| steals | **insufficient_data** | 0.2891 / 0.2601 (14) | -0.0205…+0.0996 | 3.01 (+1.62…+4.69) | 11 | -38.5 % |
| threes | **degraded** | 0.2819 / 0.2486 (70) | +0.0014…+0.0623 | -0.11 (-0.85…+0.85) | 23 | +19.7 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: assists 0.687, ra 0.836, points 0.971, threes 0.976, rebounds 0.980, pra 0.983, pr 1.000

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
| 1.60–2.00 | 54 | +7.1 % | 3.08 |
| 2.00–2.50 | 53 | -0.2 % | 2.77 |
| 2.50–3.00 | 6 | -15.0 % | 3.18 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
