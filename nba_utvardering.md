# NBA – utvärdering på framåtriktad data (2026-12-15T04:57:00+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |
| spel | 7 | 7 | 4 | 2 | 0 | – | – | 0.0 | 5.68 (–) | 5.68 | 1.00 | +100.0 % | 0.15 | – |
| skugga | 28 | 28 | 8 | 2 | 3 | +24.3 % | +33.4 % | 1.0 | 2.27 (–) | 2.27 | 1.00 | +81.5 % | 0.96 | – |
| modelltest | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **insufficient_data** | 5 | 1.90 (–) | +80.0 % | – |
| blocks | **insufficient_data** | 5 | 5.53 (–) | +100.0 % | – |
| pa | **insufficient_data** | 6 | 2.23 (–) | +83.3 % | +96.0 % |
| points | **insufficient_data** | 4 | 5.94 (–) | +100.0 % | +77.0 % |
| pr | **insufficient_data** | 1 | 2.58 (–) | +100.0 % | – |
| pra | **insufficient_data** | 2 | 0.91 (–) | +50.0 % | – |
| ra | **insufficient_data** | 1 | 5.34 (–) | +100.0 % | – |
| rebounds | **insufficient_data** | 4 | 1.38 (–) | +100.0 % | -100.0 % |
| steals | **insufficient_data** | 3 | 4.23 (–) | +100.0 % | – |
| threes | **insufficient_data** | 4 | -3.41 (–) | +0.0 % | – |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| spel | ? | 6 | 5.68 | – |
| skugga | ? | 27 | 2.27 | +24.3 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
