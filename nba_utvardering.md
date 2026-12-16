# NBA – utvärdering på framåtriktad data (2026-12-16T04:15:13+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 2 | 2 | 1 | 1 | 0 | – | – | 0.0 | 3.24 (–) | 3.24 | 1.00 | +100.0 % | 1.11 | – |
| spel | 19 | 19 | 6 | 3 | 6 | +0.5 % | +24.6 % | 1.0 | 3.50 (–) | 3.50 | 1.00 | +83.3 % | 0.96 | – |
| skugga | 50 | 50 | 11 | 3 | 27 | +10.9 % | +11.6 % | 2.0 | 2.03 (–) | 1.98 | 0.91 | +76.6 % | 1.40 | – |
| modelltest | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **insufficient_data** | 16 | 1.80 (–) | +60.0 % | -56.0 % |
| blocks | **insufficient_data** | 7 | 5.03 (–) | +100.0 % | +54.8 % |
| pa | **insufficient_data** | 7 | 1.46 (–) | +71.4 % | +24.7 % |
| points | **insufficient_data** | 11 | 4.21 (–) | +90.9 % | +89.0 % |
| pr | **insufficient_data** | 2 | 1.93 (–) | +100.0 % | +107.0 % |
| pra | **insufficient_data** | 3 | 1.51 (–) | +66.7 % | -5.5 % |
| ra | **insufficient_data** | 5 | 3.11 (–) | +100.0 % | -100.0 % |
| rebounds | **insufficient_data** | 8 | 1.92 (–) | +100.0 % | -56.8 % |
| steals | **insufficient_data** | 3 | 4.23 (–) | +100.0 % | +76.7 % |
| threes | **insufficient_data** | 9 | 0.11 (–) | +55.6 % | -100.0 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 2 | 3.24 | – |
| spel | ? | 18 | 3.50 | +0.5 % |
| skugga | ? | 41 | 1.76 | +10.9 % |
| skugga | borttagen | 3 | 2.08 | – |
| skugga | flyttad linje (för oss) | 2 | 7.01 | – |
| skugga | flyttad linje (mot oss) | 1 | 2.95 | – |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| ra | **insufficient_data** | – | – | – (–) | 0 | – |
| threes | **insufficient_data** | – | – | – (–) | 0 | – |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 2.00–2.50 | 0 | – | 3.24 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
