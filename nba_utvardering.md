# NBA – utvärdering på framåtriktad data (2026-12-19T00:03:26+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 17 | 17 | 13 | 4 | 12 | +12.2 % | +24.6 % | 2.0 | 5.25 (+3.68…+5.87) | 5.99 | 0.69 | +92.3 % | 2.17 | – |
| spel | 95 | 95 | 30 | 5 | 72 | +15.9 % | +18.9 % | 6.0 | 3.09 (+2.68…+4.47) | 3.14 | 0.88 | +78.7 % | 1.15 | – |
| skugga | 289 | 289 | 37 | 5 | 183 | -1.7 % | +0.3 % | 12.8 | 1.47 (+1.15…+2.23) | 1.37 | 0.83 | +72.6 % | 1.75 | – |
| modelltest | 68 | 68 | 13 | 2 | 33 | -10.0 % | -9.5 % | 9.3 | -0.91 (–) | -0.94 | 0.79 | +36.8 % | 0.49 | 0.2948 / 0.2482 (33) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 66 | 2.02 (+1.28…+2.04) | +70.8 % | -18.9 % |
| blocks | **ok** | 32 | 5.94 (+5.03…+8.01) | +96.3 % | +33.1 % |
| pa | **osäker** | 22 | 1.55 (-2.67…+1.95) | +68.4 % | +17.2 % |
| points | **ok** | 76 | 1.23 (+0.82…+4.11) | +78.7 % | +4.3 % |
| pr | **osäker** | 23 | 2.32 (-0.52…+3.29) | +76.5 % | +9.6 % |
| pra | **osäker** | 10 | 0.92 (-3.49…+1.50) | +66.7 % | -39.2 % |
| ra | **ok** | 33 | 1.00 (+0.11…+3.01) | +70.0 % | -16.3 % |
| rebounds | **ok** | 54 | 1.43 (+0.34…+1.67) | +82.1 % | -3.6 % |
| steals | **ok** | 40 | 4.06 (+2.68…+4.23) | +86.7 % | +21.1 % |
| threes | **osäker** | 45 | 0.28 (-0.66…+1.19) | +47.2 % | +10.2 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 9 | 5.99 | -12.6 % |
| live | borttagen | 4 | 3.57 | +86.3 % |
| spel | ? | 65 | 3.23 | +18.3 % |
| spel | borttagen | 8 | 4.94 | -6.8 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 166 | 1.34 | +0.7 % |
| skugga | borttagen | 28 | 2.16 | -24.4 % |
| skugga | flyttad linje (för oss) | 15 | 5.00 | -1.5 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | -12.6 % |
| modelltest | ? | 30 | -0.94 | -15.6 % |
| modelltest | borttagen | 8 | -0.79 | +15.3 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.3070 / 0.2811 (6) | – | -0.49 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 3 | +90.3 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| pr | **insufficient_data** | – | – | – (–) | 1 | +110.0 % |
| ra | **insufficient_data** | 0.2908 / 0.2265 (12) | – | -2.17 (–) | 1 | -100.0 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 3 | -43.0 % |
| threes | **insufficient_data** | 0.3128 / 0.2352 (9) | – | -1.20 (–) | 3 | -24.0 % |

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
| 2.00–2.50 | 5 | +33.2 % | 3.95 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
