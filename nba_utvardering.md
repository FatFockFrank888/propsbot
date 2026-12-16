# NBA – utvärdering på framåtriktad data (2026-12-16T23:56:09+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 6 | 6 | 4 | 2 | 2 | +14.0 % | -14.5 % | 1.0 | 3.24 (–) | 3.24 | 1.00 | +100.0 % | 1.11 | – |
| spel | 40 | 40 | 12 | 3 | 18 | -1.3 % | +6.1 % | 2.5 | 3.50 (–) | 3.50 | 1.00 | +83.3 % | 0.96 | – |
| skugga | 137 | 137 | 22 | 3 | 47 | -4.1 % | +1.6 % | 10.3 | 2.03 (–) | 1.98 | 0.91 | +76.6 % | 1.40 | – |
| modelltest | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **insufficient_data** | 35 | 1.80 (–) | +60.0 % | -61.1 % |
| blocks | **insufficient_data** | 13 | 5.03 (–) | +100.0 % | +42.0 % |
| pa | **insufficient_data** | 13 | 1.46 (–) | +71.4 % | +6.9 % |
| points | **insufficient_data** | 38 | 4.21 (–) | +90.9 % | +36.7 % |
| pr | **insufficient_data** | 10 | 1.93 (–) | +100.0 % | +3.5 % |
| pra | **insufficient_data** | 5 | 1.51 (–) | +66.7 % | -37.0 % |
| ra | **insufficient_data** | 14 | 3.11 (–) | +100.0 % | -100.0 % |
| rebounds | **insufficient_data** | 24 | 1.92 (–) | +100.0 % | -3.3 % |
| steals | **insufficient_data** | 9 | 4.23 (–) | +100.0 % | +76.7 % |
| threes | **insufficient_data** | 22 | 0.11 (–) | +55.6 % | +30.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 2 | 3.24 | +14.0 % |
| spel | ? | 18 | 3.50 | -1.3 % |
| skugga | ? | 41 | 1.76 | -0.0 % |
| skugga | borttagen | 3 | 2.08 | -37.7 % |
| skugga | flyttad linje (för oss) | 2 | 7.01 | -100.0 % |
| skugga | flyttad linje (mot oss) | 1 | 2.95 | +120.0 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | – | – | – (–) | 0 | – |
| blocks | **insufficient_data** | – | – | – (–) | 0 | – |
| ra | **insufficient_data** | – | – | – (–) | 1 | -100.0 % |
| steals | **insufficient_data** | – | – | – (–) | 0 | – |
| threes | **insufficient_data** | – | – | – (–) | 1 | +128.0 % |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 0 | – | – |
| 2.00–2.50 | 2 | +14.0 % | 3.24 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
