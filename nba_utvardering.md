# NBA – utvärdering på framåtriktad data (2026-12-17T01:11:00+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 8 | 8 | 5 | 2 | 2 | +14.0 % | -14.5 % | 1.0 | 5.67 (–) | 5.83 | 0.83 | +83.3 % | 1.78 | – |
| spel | 59 | 59 | 17 | 3 | 18 | -1.3 % | +6.1 % | 2.5 | 2.59 (+2.06…+5.68) | 2.91 | 0.96 | +71.4 % | 1.06 | – |
| skugga | 158 | 158 | 22 | 3 | 47 | -4.1 % | +1.6 % | 10.3 | 1.29 (+0.92…+2.27) | 1.36 | 0.87 | +69.5 % | 1.85 | – |
| modelltest | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 38 | 1.82 (+1.50…+1.90) | +65.7 % | -61.1 % |
| blocks | **ok** | 21 | 6.47 (+3.79…+7.48) | +100.0 % | +42.0 % |
| pa | **osäker** | 14 | 1.30 (-3.14…+2.23) | +69.2 % | +6.9 % |
| points | **ok** | 48 | 0.92 (+0.41…+5.94) | +75.0 % | +36.7 % |
| pr | **ok** | 11 | 2.05 (+1.27…+3.42) | +70.0 % | +3.5 % |
| pra | **osäker** | 5 | 0.81 (-0.24…+2.70) | +60.0 % | -37.0 % |
| ra | **ok** | 15 | 1.61 (+1.37…+5.34) | +69.2 % | -100.0 % |
| rebounds | **ok** | 30 | 1.52 (+1.34…+2.95) | +81.5 % | -3.3 % |
| steals | **insufficient_data** | 16 | 3.22 (–) | +81.8 % | +76.7 % |
| threes | **osäker** | 27 | -0.26 (-3.41…+1.11) | +36.0 % | +30.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 5 | 5.83 | +14.0 % |
| live | borttagen | 1 | 4.88 | – |
| spel | ? | 46 | 3.05 | -1.3 % |
| spel | borttagen | 1 | 4.88 | – |
| spel | flyttad linje (mot oss) | 2 | -9.05 | – |
| skugga | ? | 113 | 1.27 | -0.0 % |
| skugga | borttagen | 12 | 1.30 | -37.7 % |
| skugga | flyttad linje (för oss) | 10 | 6.57 | -100.0 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | +120.0 % |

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
| 1.60–2.00 | 0 | – | 9.34 |
| 2.00–2.50 | 2 | +14.0 % | 2.00 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
