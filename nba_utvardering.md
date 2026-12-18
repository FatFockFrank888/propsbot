# NBA – utvärdering på framåtriktad data (2026-12-18T01:13:32+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 12 | 12 | 8 | 3 | 8 | +13.5 % | +30.5 % | 1.4 | 5.26 (+3.24…+6.55) | 6.12 | 0.70 | +90.0 % | 2.01 | – |
| spel | 72 | 72 | 20 | 4 | 59 | +17.6 % | +21.4 % | 6.0 | 3.08 (+2.64…+4.87) | 3.22 | 0.89 | +77.3 % | 1.05 | – |
| skugga | 190 | 190 | 26 | 5 | 157 | +0.1 % | +3.0 % | 10.4 | 1.57 (+1.26…+2.62) | 1.54 | 0.87 | +73.6 % | 1.75 | – |
| modelltest | 37 | 37 | 4 | 2 | 0 | – | – | 0.0 | -1.10 (–) | -1.38 | 0.78 | +34.8 % | 0.55 | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 43 | 2.08 (+1.72…+2.95) | +71.4 % | -10.5 % |
| blocks | **ok** | 27 | 5.94 (+5.03…+8.01) | +96.3 % | +30.3 % |
| pa | **osäker** | 14 | 1.09 (-3.14…+2.23) | +64.3 % | +17.2 % |
| points | **ok** | 54 | 1.33 (+1.15…+5.05) | +78.8 % | +9.8 % |
| pr | **osäker** | 15 | 2.13 (-0.52…+3.29) | +73.3 % | -6.0 % |
| pra | **osäker** | 6 | 0.81 (-0.24…+2.70) | +60.0 % | -27.0 % |
| ra | **ok** | 17 | 1.10 (+0.51…+3.85) | +70.6 % | -31.9 % |
| rebounds | **ok** | 38 | 1.69 (+1.50…+2.14) | +85.3 % | -0.9 % |
| steals | **ok** | 28 | 4.58 (+2.68…+6.03) | +89.5 % | +39.4 % |
| threes | **osäker** | 32 | 0.15 (-0.98…+1.28) | +44.8 % | +10.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 7 | 6.12 | -6.8 % |
| live | borttagen | 3 | 3.25 | +74.5 % |
| spel | ? | 58 | 3.33 | +18.0 % |
| spel | borttagen | 6 | 4.70 | +16.3 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 143 | 1.49 | +2.9 % |
| skugga | borttagen | 16 | 2.16 | -30.8 % |
| skugga | flyttad linje (för oss) | 13 | 5.84 | +10.7 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | -12.6 % |
| modelltest | ? | 18 | -1.38 | – |
| modelltest | borttagen | 5 | -0.08 | – |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | – | – | 1.14 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | – | – | 1.44 (–) | 2 | +71.5 % |
| pr | **insufficient_data** | – | – | – (–) | 0 | – |
| ra | **insufficient_data** | – | – | -2.49 (–) | 1 | -100.0 % |
| steals | **insufficient_data** | – | – | 1.71 (–) | 1 | +71.0 % |
| threes | **insufficient_data** | – | – | -1.62 (–) | 3 | -24.0 % |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 5 | +36.0 % | 6.69 |
| 2.00–2.50 | 3 | -24.0 % | 3.82 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
