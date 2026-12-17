# NBA – utvärdering på framåtriktad data (2026-12-17T04:10:33+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 8 | 8 | 5 | 2 | 3 | +31.3 % | +12.3 % | 1.0 | 4.93 (–) | 5.20 | 0.75 | +87.5 % | 2.04 | – |
| spel | 59 | 59 | 17 | 3 | 37 | +18.1 % | +23.0 % | 2.5 | 2.95 (+2.41…+5.68) | 3.00 | 0.93 | +76.3 % | 1.02 | – |
| skugga | 161 | 161 | 22 | 3 | 106 | +7.9 % | +11.8 % | 10.4 | 1.43 (+1.18…+2.27) | 1.40 | 0.86 | +71.4 % | 1.71 | – |
| modelltest | 0 | 0 | 0 | 0 | 0 | – | – | 0.0 | – (–) | – | – | – | – | – |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 39 | 1.91 (+1.72…+1.90) | +69.2 % | -10.8 % |
| blocks | **ok** | 21 | 5.84 (+3.79…+7.17) | +100.0 % | +42.5 % |
| pa | **osäker** | 14 | 1.09 (-3.14…+2.23) | +64.3 % | +13.9 % |
| points | **ok** | 48 | 1.24 (+1.02…+5.94) | +77.1 % | +9.8 % |
| pr | **ok** | 11 | 2.19 (+1.27…+3.42) | +72.7 % | -16.3 % |
| pra | **osäker** | 5 | 0.81 (-0.24…+2.70) | +60.0 % | -52.8 % |
| ra | **ok** | 15 | 0.98 (+0.28…+5.34) | +66.7 % | -61.2 % |
| rebounds | **ok** | 32 | 1.68 (+1.38…+2.95) | +84.4 % | +40.2 % |
| steals | **insufficient_data** | 16 | 4.59 (–) | +87.5 % | +62.7 % |
| threes | **osäker** | 27 | 0.02 (-3.41…+1.11) | +40.7 % | +49.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 6 | 5.20 | +14.0 % |
| live | borttagen | 2 | 4.14 | +66.0 % |
| spel | ? | 54 | 3.11 | +17.3 % |
| spel | borttagen | 3 | 7.97 | +66.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 129 | 1.32 | +13.4 % |
| skugga | borttagen | 15 | 2.20 | -32.8 % |
| skugga | flyttad linje (för oss) | 11 | 6.29 | +3.7 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | -12.6 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | – | – | – (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | – | – | – (–) | 0 | – |
| ra | **insufficient_data** | – | – | – (–) | 1 | -100.0 % |
| steals | **insufficient_data** | – | – | – (–) | 0 | – |
| threes | **insufficient_data** | – | – | – (–) | 1 | +128.0 % |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 1 | +66.0 % | 6.69 |
| 2.00–2.50 | 2 | +14.0 % | 2.00 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
