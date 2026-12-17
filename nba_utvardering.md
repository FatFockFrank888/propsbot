# NBA – utvärdering på framåtriktad data (2026-12-17T00:46:38+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 7 | 7 | 4 | 2 | 2 | +14.0 % | -14.5 % | 1.0 | 3.79 (–) | 3.24 | 0.67 | +100.0 % | 2.31 | – |
| spel | 52 | 52 | 16 | 3 | 18 | -1.3 % | +6.1 % | 2.5 | 2.33 (+1.33…+5.68) | 2.73 | 0.95 | +71.8 % | 1.07 | – |
| skugga | 151 | 151 | 22 | 3 | 47 | -4.1 % | +1.6 % | 10.3 | 1.42 (+0.95…+2.27) | 1.60 | 0.87 | +70.4 % | 1.84 | – |
| modelltest | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 38 | 1.73 (+1.13…+1.90) | +62.1 % | -61.1 % |
| blocks | **ok** | 21 | 5.24 (+3.79…+5.53) | +100.0 % | +42.0 % |
| pa | **osäker** | 13 | 1.94 (-3.14…+3.07) | +80.0 % | +6.9 % |
| points | **osäker** | 41 | 0.64 (-0.11…+5.94) | +71.9 % | +36.7 % |
| pr | **ok** | 11 | 1.93 (+1.27…+3.48) | +66.7 % | +3.5 % |
| pra | **osäker** | 5 | 0.26 (-3.49…+2.70) | +50.0 % | -37.0 % |
| ra | **ok** | 15 | 2.76 (+2.36…+5.34) | +80.0 % | -100.0 % |
| rebounds | **ok** | 28 | 1.45 (+1.12…+2.95) | +80.0 % | -3.3 % |
| steals | **insufficient_data** | 14 | 4.50 (–) | +100.0 % | +76.7 % |
| threes | **osäker** | 24 | -0.53 (-3.41…+1.11) | +37.5 % | +30.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 2 | 3.24 | +14.0 % |
| live | borttagen | 1 | 4.88 | – |
| spel | ? | 36 | 2.89 | -1.3 % |
| spel | borttagen | 1 | 4.88 | – |
| spel | flyttad linje (mot oss) | 2 | -9.05 | – |
| skugga | ? | 85 | 1.46 | -0.0 % |
| skugga | borttagen | 9 | 0.86 | -37.7 % |
| skugga | flyttad linje (för oss) | 9 | 6.77 | -100.0 % |
| skugga | flyttad linje (mot oss) | 5 | -7.91 | +120.0 % |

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
| 1.60–2.00 | 0 | – | 4.88 |
| 2.00–2.50 | 2 | +14.0 % | 3.24 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
