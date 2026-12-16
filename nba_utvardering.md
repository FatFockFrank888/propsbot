# NBA – utvärdering på framåtriktad data (2026-12-16T03:13:15+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |
| spel | 15 | 15 | 6 | 3 | 6 | +0.5 % | +24.6 % | 1.0 | 3.61 (–) | 3.61 | 1.00 | +83.3 % | 0.66 | – |
| skugga | 47 | 47 | 10 | 3 | 27 | +10.9 % | +11.6 % | 2.0 | 2.05 (–) | 2.01 | 0.95 | +78.4 % | 0.94 | – |
| modelltest | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **insufficient_data** | 16 | 1.61 (–) | +70.0 % | -56.0 % |
| blocks | **insufficient_data** | 5 | 5.53 (–) | +100.0 % | +54.8 % |
| pa | **insufficient_data** | 7 | 1.46 (–) | +71.4 % | +24.7 % |
| points | **insufficient_data** | 10 | 5.79 (–) | +100.0 % | +89.0 % |
| pr | **insufficient_data** | 2 | 1.93 (–) | +100.0 % | +107.0 % |
| pra | **insufficient_data** | 3 | 1.51 (–) | +66.7 % | -5.5 % |
| ra | **insufficient_data** | 2 | 3.42 (–) | +100.0 % | -100.0 % |
| rebounds | **insufficient_data** | 7 | 1.71 (–) | +100.0 % | -56.8 % |
| steals | **insufficient_data** | 3 | 4.23 (–) | +100.0 % | +76.7 % |
| threes | **insufficient_data** | 7 | -2.31 (–) | +20.0 % | -100.0 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| spel | ? | 12 | 3.61 | +0.5 % |
| skugga | ? | 34 | 1.77 | +10.9 % |
| skugga | borttagen | 2 | 2.86 | – |
| skugga | flyttad linje (för oss) | 1 | 10.04 | – |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
