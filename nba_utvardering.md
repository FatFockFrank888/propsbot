# NBA – utvärdering på framåtriktad data (2026-12-18T05:12:32+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 12 | 12 | 8 | 3 | 10 | +34.6 % | +55.8 % | 1.4 | 5.31 (+3.24…+6.06) | 5.99 | 0.75 | +91.7 % | 1.99 | – |
| spel | 76 | 76 | 23 | 5 | 66 | +17.6 % | +22.7 % | 6.0 | 3.04 (+2.64…+4.37) | 3.16 | 0.90 | +77.8 % | 1.00 | – |
| skugga | 213 | 213 | 33 | 5 | 174 | +0.4 % | +2.7 % | 11.3 | 1.56 (+1.26…+2.33) | 1.52 | 0.87 | +73.8 % | 1.71 | – |
| modelltest | 63 | 63 | 12 | 2 | 23 | -25.7 % | -25.0 % | 8.9 | -1.03 (–) | -1.19 | 0.82 | +36.4 % | 0.23 | 0.3156 / 0.2567 (23) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 48 | 1.97 (+1.72…+2.18) | +69.8 % | -16.9 % |
| blocks | **ok** | 27 | 5.94 (+5.03…+8.01) | +96.3 % | +33.1 % |
| pa | **osäker** | 14 | 1.09 (-3.14…+2.23) | +64.3 % | +17.2 % |
| points | **ok** | 59 | 1.38 (+1.15…+4.78) | +79.6 % | +8.3 % |
| pr | **osäker** | 16 | 2.13 (-0.52…+3.29) | +73.3 % | +9.6 % |
| pra | **osäker** | 6 | 0.92 (-3.49…+1.50) | +66.7 % | -27.0 % |
| ra | **ok** | 20 | 1.10 (+0.51…+3.85) | +70.6 % | -16.3 % |
| rebounds | **ok** | 44 | 1.52 (+0.28…+1.75) | +82.9 % | -0.7 % |
| steals | **ok** | 28 | 4.32 (+2.68…+4.23) | +89.3 % | +49.2 % |
| threes | **osäker** | 39 | 0.28 (-0.98…+1.35) | +50.0 % | +2.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 9 | 5.99 | +12.4 % |
| live | borttagen | 3 | 3.25 | +86.3 % |
| spel | ? | 64 | 3.26 | +20.5 % |
| spel | borttagen | 6 | 4.70 | -6.8 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 151 | 1.50 | +2.7 % |
| skugga | borttagen | 16 | 2.16 | -24.4 % |
| skugga | flyttad linje (för oss) | 14 | 5.23 | +6.8 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | -12.6 % |
| modelltest | ? | 27 | -1.19 | -33.6 % |
| modelltest | borttagen | 6 | -0.35 | +2.6 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.3109 / 0.2959 (4) | – | -0.16 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 3 | +90.3 % |
| pr | **insufficient_data** | – | – | – (–) | 1 | +110.0 % |
| ra | **insufficient_data** | 0.2979 / 0.2295 (10) | – | -2.17 (–) | 1 | -100.0 % |
| steals | **insufficient_data** | 0.3760 / 0.3709 (2) | – | 1.53 (–) | 1 | +71.0 % |
| threes | **insufficient_data** | 0.3364 / 0.2385 (6) | – | -1.81 (–) | 3 | -24.0 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 23 | 0.2567 | 0.2567 | 0.3156 | – |
| p_modell_min | 23 | 0.3310 | 0.2567 | 0.3156 | – |
| p_faktorer | 23 | 0.2583 | 0.2567 | 0.3156 | – |
| p_faktorer_ra | 23 | 0.3313 | 0.2567 | 0.3156 | – |
| p_betyg | 23 | 0.2579 | 0.2567 | 0.3156 | – |
| p_betyg_ra | 23 | 0.2980 | 0.2567 | 0.3156 | – |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 5 | +36.0 % | 6.37 |
| 2.00–2.50 | 5 | +33.2 % | 3.82 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
