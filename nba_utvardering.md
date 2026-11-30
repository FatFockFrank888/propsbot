# NBA – utvärdering på framåtriktad data (2026-11-30T23:51:31+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 61 | 61 | 54 | 24 | 57 | -0.0 % | +1.4 % | 5.7 | 2.94 (+2.30…+3.65) | 2.89 | 0.93 | +86.0 % | 2.35 | – |
| spel | 608 | 608 | 204 | 29 | 566 | +5.8 % | +4.7 % | 14.5 | 2.19 (+1.86…+2.56) | 2.11 | 0.83 | +77.5 % | 2.45 | – |
| skugga | 1837 | 1837 | 220 | 29 | 1717 | +1.9 % | +1.9 % | 39.8 | 0.90 (+0.71…+1.11) | 0.77 | 0.84 | +67.0 % | 1.70 | – |
| modelltest | 1151 | 1151 | 150 | 21 | 1093 | +4.7 % | +4.6 % | 34.4 | -0.03 (-0.36…+0.42) | -0.12 | 0.81 | +45.9 % | 1.76 | 0.2724 / 0.2437 (595) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 409 | 1.28 (+0.65…+1.67) | +72.4 % | +3.7 % |
| blocks | **ok** | 25 | 3.93 (+2.75…+4.67) | +96.0 % | +20.2 % |
| pa | **osäker** | 59 | 0.80 (-1.03…+1.16) | +63.2 % | +0.6 % |
| points | **ok** | 853 | 1.26 (+0.76…+1.45) | +68.0 % | +0.8 % |
| pr | **ok** | 118 | 1.67 (+0.82…+2.49) | +74.3 % | -2.7 % |
| pra | **ok** | 49 | 1.11 (+0.24…+2.38) | +68.8 % | -25.0 % |
| ra | **osäker** | 146 | 0.57 (-0.59…+1.13) | +63.2 % | +12.4 % |
| rebounds | **ok** | 507 | 0.94 (+0.61…+1.27) | +70.3 % | -1.9 % |
| steals | **ok** | 58 | 4.07 (+3.09…+6.56) | +93.1 % | +41.8 % |
| threes | **ok** | 282 | 1.26 (+0.57…+1.72) | +67.5 % | +8.7 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 35 | 2.83 | +0.9 % |
| live | borttagen | 4 | 3.62 | -53.5 % |
| live | flyttad linje (för oss) | 2 | 7.04 | -14.0 % |
| live | verifierad | 16 | 2.48 | +12.9 % |
| spel | ? | 204 | 2.38 | +10.0 % |
| spel | borttagen | 72 | 2.60 | -17.7 % |
| spel | flyttad linje (för oss) | 48 | 4.56 | +2.9 % |
| spel | flyttad linje (mot oss) | 12 | -3.98 | -13.3 % |
| spel | verifierad | 234 | 1.74 | +8.4 % |
| skugga | ? | 644 | 0.48 | +1.7 % |
| skugga | borttagen | 216 | 1.27 | -4.5 % |
| skugga | flyttad linje (för oss) | 229 | 4.79 | +15.6 % |
| skugga | flyttad linje (mot oss) | 56 | -4.48 | -10.7 % |
| skugga | verifierad | 625 | 0.27 | +0.0 % |
| modelltest | ? | 232 | -0.03 | -3.0 % |
| modelltest | borttagen | 146 | 0.30 | +0.5 % |
| modelltest | flyttad linje (för oss) | 112 | 4.43 | +13.5 % |
| modelltest | flyttad linje (mot oss) | 50 | -6.18 | -24.9 % |
| modelltest | verifierad | 568 | -0.45 | +10.8 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **shadow** | 0.2383 / 0.2315 (94) | -0.0376…+0.0516 | 1.05 (+0.23…+1.91) | 12 | -22.8 % |
| blocks | **insufficient_data** | 0.1919 / 0.2085 (5) | -0.1012…+0.0132 | 3.39 (+1.65…+4.04) | 0 | – |
| pa | **insufficient_data** | 0.3044 / 0.2521 (25) | +0.0103…+0.0948 | -1.44 (-2.23…-0.88) | 1 | +110.0 % |
| points | **shadow** | 0.2612 / 0.2412 (166) | -0.0100…+0.0477 | -0.46 (-0.87…+0.13) | 12 | -3.3 % |
| pr | **degraded** | 0.3142 / 0.2545 (61) | +0.0433…+0.0794 | -0.23 (-1.87…+1.26) | 2 | -7.0 % |
| pra | **shadow** | 0.3242 / 0.2511 (44) | -0.0047…+0.1249 | -0.08 (-0.94…+0.87) | 1 | -100.0 % |
| ra | **shadow** | 0.2432 / 0.2430 (39) | -0.0407…+0.0568 | 0.10 (-0.90…+0.96) | 2 | +100.5 % |
| rebounds | **degraded** | 0.2792 / 0.2488 (102) | +0.0021…+0.0675 | -0.33 (-0.80…+0.11) | 17 | -4.1 % |
| steals | **insufficient_data** | 0.3038 / 0.2473 (9) | -0.0174…+0.1264 | 3.50 (+1.74…+5.15) | 0 | – |
| threes | **shadow** | 0.2720 / 0.2446 (50) | -0.0135…+0.0639 | 0.11 (-0.74…+1.26) | 10 | +18.5 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 7 marknader: ra 0.507, assists 0.628, threes 0.913, pra 0.967, points 0.970, rebounds 0.984, pr 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 340 | 0.2454 | 0.2453 | 0.2782 | -0.0015…+0.0022 |
| p_modell_min | 340 | 0.2871 | 0.2453 | 0.2782 | +0.0233…+0.0619 |
| p_faktorer | 318 | 0.2455 | 0.2445 | 0.2807 | -0.0021…+0.0048 |
| p_faktorer_ra | 318 | 0.2734 | 0.2445 | 0.2807 | +0.0119…+0.0540 |
| p_betyg | 246 | 0.2426 | 0.2418 | 0.2671 | -0.0028…+0.0059 |
| p_betyg_ra | 246 | 0.2806 | 0.2418 | 0.2671 | +0.0154…+0.0724 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 27 | +16.1 % | 3.57 |
| 2.00–2.50 | 26 | -11.0 % | 2.30 |
| 2.50–3.00 | 4 | -37.5 % | 2.83 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
