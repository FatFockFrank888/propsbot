# NBA – utvärdering på framåtriktad data (2026-12-17T23:09:28+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 12 | 12 | 8 | 3 | 8 | +13.5 % | +30.5 % | 1.4 | 4.93 (–) | 5.20 | 0.75 | +87.5 % | 2.04 | – |
| spel | 68 | 68 | 20 | 4 | 59 | +17.6 % | +21.4 % | 6.0 | 2.95 (+2.41…+5.68) | 3.00 | 0.93 | +76.3 % | 1.02 | – |
| skugga | 180 | 180 | 25 | 4 | 157 | +0.1 % | +3.0 % | 10.4 | 1.43 (+1.18…+2.27) | 1.40 | 0.86 | +71.4 % | 1.71 | – |
| modelltest | 29 | 29 | 3 | 1 | 0 | – | – | 0.0 | – (–) | – | 0.00 | – | – | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 42 | 1.91 (+1.72…+1.90) | +69.2 % | -10.5 % |
| blocks | **ok** | 26 | 5.84 (+3.79…+7.17) | +100.0 % | +30.3 % |
| pa | **osäker** | 14 | 1.09 (-3.14…+2.23) | +64.3 % | +17.2 % |
| points | **ok** | 53 | 1.24 (+1.02…+5.94) | +77.1 % | +9.8 % |
| pr | **ok** | 15 | 2.19 (+1.27…+3.42) | +72.7 % | -6.0 % |
| pra | **osäker** | 6 | 0.81 (-0.24…+2.70) | +60.0 % | -27.0 % |
| ra | **ok** | 17 | 0.98 (+0.28…+5.34) | +66.7 % | -31.9 % |
| rebounds | **ok** | 35 | 1.68 (+1.38…+2.95) | +84.4 % | -0.9 % |
| steals | **insufficient_data** | 23 | 4.59 (–) | +87.5 % | +39.4 % |
| threes | **osäker** | 29 | 0.02 (-3.41…+1.11) | +40.7 % | +10.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 6 | 5.20 | -6.8 % |
| live | borttagen | 2 | 4.14 | +74.5 % |
| spel | ? | 54 | 3.11 | +18.0 % |
| spel | borttagen | 3 | 7.97 | +16.3 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 129 | 1.32 | +2.9 % |
| skugga | borttagen | 15 | 2.20 | -30.8 % |
| skugga | flyttad linje (för oss) | 11 | 6.29 | +10.7 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | -12.6 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | – | – | – (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | – | – | – (–) | 2 | +71.5 % |
| pr | **insufficient_data** | – | – | – (–) | 0 | – |
| ra | **insufficient_data** | – | – | – (–) | 1 | -100.0 % |
| steals | **insufficient_data** | – | – | – (–) | 1 | +71.0 % |
| threes | **insufficient_data** | – | – | – (–) | 3 | -24.0 % |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 5 | +36.0 % | 6.69 |
| 2.00–2.50 | 3 | -24.0 % | 2.00 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
