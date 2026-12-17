# NBA – utvärdering på framåtriktad data (2026-12-17T02:22:38+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 8 | 8 | 5 | 2 | 2 | +14.0 % | -14.5 % | 1.0 | 5.67 (–) | 5.83 | 0.83 | +83.3 % | 1.78 | – |
| spel | 59 | 59 | 17 | 3 | 18 | -1.3 % | +6.1 % | 2.5 | 2.95 (+2.41…+5.68) | 3.02 | 0.95 | +75.4 % | 0.95 | – |
| skugga | 160 | 160 | 22 | 3 | 47 | -4.1 % | +1.6 % | 10.3 | 1.38 (+1.10…+2.27) | 1.33 | 0.86 | +69.9 % | 1.78 | – |
| modelltest | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 39 | 1.94 (+1.75…+1.90) | +68.4 % | -61.1 % |
| blocks | **ok** | 21 | 6.09 (+3.79…+7.17) | +100.0 % | +42.0 % |
| pa | **osäker** | 14 | 1.09 (-3.14…+2.23) | +64.3 % | +6.9 % |
| points | **ok** | 48 | 1.23 (+0.99…+5.94) | +76.6 % | +36.7 % |
| pr | **ok** | 11 | 2.19 (+1.27…+3.42) | +72.7 % | +3.5 % |
| pra | **osäker** | 5 | 0.81 (-0.24…+2.70) | +60.0 % | -37.0 % |
| ra | **ok** | 15 | 1.04 (+0.28…+5.34) | +64.3 % | -100.0 % |
| rebounds | **ok** | 31 | 1.49 (+1.30…+2.95) | +82.1 % | -3.3 % |
| steals | **insufficient_data** | 16 | 5.13 (–) | +84.6 % | +76.7 % |
| threes | **osäker** | 27 | 0.02 (-3.41…+1.11) | +40.7 % | +30.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 5 | 5.83 | +14.0 % |
| live | borttagen | 1 | 4.88 | – |
| spel | ? | 53 | 3.13 | -1.3 % |
| spel | borttagen | 2 | 10.26 | – |
| spel | flyttad linje (mot oss) | 2 | -9.05 | – |
| skugga | ? | 122 | 1.25 | -0.0 % |
| skugga | borttagen | 14 | 2.35 | -37.7 % |
| skugga | flyttad linje (för oss) | 11 | 6.29 | -100.0 % |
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
