# NBA – utvärdering på framåtriktad data (2026-12-18T23:50:21+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 17 | 17 | 13 | 4 | 12 | +12.2 % | +24.6 % | 2.0 | 5.31 (+3.24…+6.06) | 5.99 | 0.75 | +91.7 % | 1.99 | – |
| spel | 94 | 94 | 29 | 5 | 72 | +15.9 % | +18.9 % | 6.0 | 3.04 (+2.64…+4.37) | 3.16 | 0.90 | +77.8 % | 1.00 | – |
| skugga | 285 | 285 | 37 | 5 | 183 | -1.7 % | +0.3 % | 12.8 | 1.56 (+1.26…+2.33) | 1.52 | 0.87 | +73.8 % | 1.71 | – |
| modelltest | 68 | 68 | 13 | 2 | 33 | -10.0 % | -9.5 % | 9.3 | -1.03 (–) | -1.19 | 0.82 | +36.4 % | 0.23 | 0.2948 / 0.2482 (33) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 66 | 1.97 (+1.72…+2.18) | +69.8 % | -18.9 % |
| blocks | **ok** | 30 | 5.94 (+5.03…+8.01) | +96.3 % | +33.1 % |
| pa | **osäker** | 22 | 1.09 (-3.14…+2.23) | +64.3 % | +17.2 % |
| points | **ok** | 76 | 1.38 (+1.15…+4.78) | +79.6 % | +4.3 % |
| pr | **osäker** | 23 | 2.13 (-0.52…+3.29) | +73.3 % | +9.6 % |
| pra | **osäker** | 10 | 0.92 (-3.49…+1.50) | +66.7 % | -39.2 % |
| ra | **ok** | 33 | 1.10 (+0.51…+3.85) | +70.6 % | -16.3 % |
| rebounds | **ok** | 53 | 1.52 (+0.28…+1.75) | +82.9 % | -3.6 % |
| steals | **ok** | 38 | 4.32 (+2.68…+4.23) | +89.3 % | +21.1 % |
| threes | **osäker** | 45 | 0.28 (-0.98…+1.35) | +50.0 % | +10.2 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 9 | 5.99 | -12.6 % |
| live | borttagen | 3 | 3.25 | +86.3 % |
| spel | ? | 64 | 3.26 | +18.3 % |
| spel | borttagen | 6 | 4.70 | -6.8 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 151 | 1.50 | +0.7 % |
| skugga | borttagen | 16 | 2.16 | -24.4 % |
| skugga | flyttad linje (för oss) | 14 | 5.23 | -1.5 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | -12.6 % |
| modelltest | ? | 27 | -1.19 | -15.6 % |
| modelltest | borttagen | 6 | -0.35 | +15.3 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.3070 / 0.2811 (6) | – | -0.16 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 3 | +90.3 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| pr | **insufficient_data** | – | – | – (–) | 1 | +110.0 % |
| ra | **insufficient_data** | 0.2908 / 0.2265 (12) | – | -2.17 (–) | 1 | -100.0 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 3 | -43.0 % |
| threes | **insufficient_data** | 0.3128 / 0.2352 (9) | – | -1.81 (–) | 3 | -24.0 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 33 | 0.2482 | 0.2482 | 0.2948 | – |
| p_modell_min | 33 | 0.3068 | 0.2482 | 0.2948 | – |
| p_faktorer | 33 | 0.2492 | 0.2482 | 0.2948 | – |
| p_faktorer_ra | 33 | 0.3012 | 0.2482 | 0.2948 | – |
| p_betyg | 33 | 0.2490 | 0.2482 | 0.2948 | – |
| p_betyg_ra | 33 | 0.2808 | 0.2482 | 0.2948 | – |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 7 | -2.9 % | 6.37 |
| 2.00–2.50 | 5 | +33.2 % | 3.82 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
