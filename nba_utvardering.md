# NBA – utvärdering på framåtriktad data (2026-12-18T02:52:50+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 12 | 12 | 8 | 3 | 8 | +13.5 % | +30.5 % | 1.4 | 5.31 (+3.24…+6.06) | 5.99 | 0.75 | +91.7 % | 1.99 | – |
| spel | 75 | 75 | 22 | 5 | 59 | +17.6 % | +21.4 % | 6.0 | 3.04 (+2.64…+4.37) | 3.16 | 0.90 | +77.8 % | 1.00 | – |
| skugga | 195 | 195 | 28 | 5 | 157 | +0.1 % | +3.0 % | 10.4 | 1.56 (+1.26…+2.33) | 1.52 | 0.87 | +73.8 % | 1.71 | – |
| modelltest | 47 | 47 | 6 | 2 | 0 | – | – | 0.0 | -1.03 (–) | -1.19 | 0.82 | +36.4 % | 0.23 | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 47 | 1.97 (+1.72…+2.18) | +69.8 % | -10.5 % |
| blocks | **ok** | 27 | 5.94 (+5.03…+8.01) | +96.3 % | +30.3 % |
| pa | **osäker** | 14 | 1.09 (-3.14…+2.23) | +64.3 % | +17.2 % |
| points | **ok** | 54 | 1.38 (+1.15…+4.78) | +79.6 % | +9.8 % |
| pr | **osäker** | 16 | 2.13 (-0.52…+3.29) | +73.3 % | -6.0 % |
| pra | **osäker** | 6 | 0.92 (-3.49…+1.50) | +66.7 % | -27.0 % |
| ra | **ok** | 18 | 1.10 (+0.51…+3.85) | +70.6 % | -31.9 % |
| rebounds | **ok** | 39 | 1.52 (+0.28…+1.75) | +82.9 % | -0.9 % |
| steals | **ok** | 28 | 4.32 (+2.68…+4.23) | +89.3 % | +39.4 % |
| threes | **osäker** | 33 | 0.28 (-0.98…+1.35) | +50.0 % | +10.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 9 | 5.99 | -6.8 % |
| live | borttagen | 3 | 3.25 | +74.5 % |
| spel | ? | 64 | 3.26 | +18.0 % |
| spel | borttagen | 6 | 4.70 | +16.3 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 151 | 1.50 | +2.9 % |
| skugga | borttagen | 16 | 2.16 | -30.8 % |
| skugga | flyttad linje (för oss) | 14 | 5.23 | +10.7 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | -12.6 % |
| modelltest | ? | 27 | -1.19 | – |
| modelltest | borttagen | 6 | -0.35 | – |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | – | – | -0.16 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | – | – | 1.44 (–) | 2 | +71.5 % |
| pr | **insufficient_data** | – | – | – (–) | 0 | – |
| ra | **insufficient_data** | – | – | -2.17 (–) | 1 | -100.0 % |
| steals | **insufficient_data** | – | – | 1.53 (–) | 1 | +71.0 % |
| threes | **insufficient_data** | – | – | -1.81 (–) | 3 | -24.0 % |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 5 | +36.0 % | 6.37 |
| 2.00–2.50 | 3 | -24.0 % | 3.82 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
