# NBA – utvärdering på framåtriktad data (2026-12-26T00:02:48+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 27 | 27 | 23 | 9 | 26 | +13.9 % | +17.4 % | 5.0 | 4.17 (+2.37…+5.35) | 4.54 | 0.74 | +85.2 % | 2.61 | – |
| spel | 214 | 214 | 74 | 11 | 202 | +3.0 % | +3.3 % | 15.4 | 2.64 (+2.25…+3.02) | 2.51 | 0.87 | +73.3 % | 1.46 | – |
| skugga | 693 | 693 | 84 | 11 | 642 | -1.1 % | -0.1 % | 26.3 | 1.45 (+1.15…+1.78) | 1.31 | 0.81 | +71.3 % | 1.95 | – |
| modelltest | 96 | 96 | 18 | 3 | 74 | -3.7 % | -3.9 % | 9.3 | -0.99 (-1.56…-0.69) | -0.89 | 0.81 | +33.3 % | 0.81 | 0.2867 / 0.2537 (74) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 156 | 1.29 (+0.40…+1.38) | +63.2 % | -12.5 % |
| blocks | **ok** | 57 | 5.49 (+4.86…+6.85) | +96.5 % | +11.2 % |
| pa | **osäker** | 47 | 1.55 (-0.45…+1.70) | +70.5 % | +14.1 % |
| points | **ok** | 181 | 1.93 (+1.37…+2.64) | +78.4 % | +2.1 % |
| pr | **ok** | 64 | 1.76 (+0.13…+2.45) | +75.8 % | -4.3 % |
| pra | **ok** | 24 | 1.44 (+0.32…+2.23) | +62.5 % | -1.9 % |
| ra | **ok** | 75 | 1.12 (+0.90…+1.73) | +76.4 % | -10.6 % |
| rebounds | **ok** | 140 | 0.90 (+0.12…+1.44) | +70.8 % | -4.1 % |
| steals | **ok** | 77 | 4.12 (+2.89…+4.93) | +89.3 % | -0.5 % |
| threes | **osäker** | 113 | 0.64 (-0.35…+1.75) | +50.0 % | +22.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 20 | 4.54 | +9.7 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 181 | 2.49 | +6.4 % |
| spel | borttagen | 25 | 3.82 | -29.2 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 507 | 1.19 | -0.5 % |
| skugga | borttagen | 105 | 1.92 | -1.5 % |
| skugga | flyttad linje (för oss) | 48 | 5.77 | -9.9 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 67 | -0.88 | +2.1 % |
| modelltest | borttagen | 15 | -0.79 | -37.1 % |
| modelltest | flyttad linje (för oss) | 1 | -1.52 | – |
| modelltest | flyttad linje (mot oss) | 1 | -10.89 | – |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 2 | +5.0 % |
| pra | **insufficient_data** | 0.2558 / 0.2568 (8) | – | -1.56 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 5 | +33.0 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 74 | 0.2536 | 0.2537 | 0.2867 | -0.0009…+0.0024 |
| p_modell_min | 74 | 0.2938 | 0.2537 | 0.2867 | +0.0024…+0.0587 |
| p_faktorer | 74 | 0.2539 | 0.2537 | 0.2867 | -0.0018…+0.0010 |
| p_faktorer_ra | 74 | 0.2921 | 0.2537 | 0.2867 | -0.0271…+0.0530 |
| p_betyg | 74 | 0.2538 | 0.2537 | 0.2867 | -0.0028…+0.0008 |
| p_betyg_ra | 74 | 0.2765 | 0.2537 | 0.2867 | -0.0311…+0.0326 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 13 | -8.8 % | 5.46 |
| 2.00–2.50 | 11 | +37.7 % | 2.82 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
