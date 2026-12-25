# NBA – utvärdering på framåtriktad data (2026-12-25T20:57:42+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 27 | 27 | 23 | 9 | 25 | +10.2 % | +15.1 % | 5.0 | 4.17 (+2.37…+5.35) | 4.54 | 0.74 | +85.2 % | 2.61 | – |
| spel | 213 | 213 | 74 | 11 | 200 | +3.0 % | +3.2 % | 15.4 | 2.69 (+2.37…+3.03) | 2.55 | 0.87 | +74.3 % | 1.48 | – |
| skugga | 691 | 691 | 84 | 11 | 632 | -1.5 % | -0.7 % | 26.1 | 1.48 (+1.18…+1.80) | 1.34 | 0.81 | +71.4 % | 1.96 | – |
| modelltest | 95 | 95 | 18 | 3 | 70 | -6.4 % | -6.7 % | 9.3 | -0.75 (-1.03…+0.13) | -0.82 | 0.83 | +35.5 % | 1.02 | 0.2914 / 0.2544 (70) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 156 | 1.29 (+0.40…+1.38) | +63.2 % | -12.5 % |
| blocks | **ok** | 57 | 5.49 (+4.86…+6.85) | +96.5 % | +13.2 % |
| pa | **osäker** | 47 | 1.55 (-0.48…+1.84) | +69.0 % | +12.1 % |
| points | **ok** | 180 | 1.94 (+1.35…+2.67) | +78.5 % | +1.6 % |
| pr | **ok** | 64 | 1.76 (+0.13…+2.45) | +75.8 % | -4.0 % |
| pra | **ok** | 24 | 1.40 (+0.32…+2.23) | +60.9 % | -1.9 % |
| ra | **ok** | 75 | 1.14 (+0.91…+1.75) | +77.1 % | -16.3 % |
| rebounds | **ok** | 140 | 0.91 (+0.11…+1.46) | +70.9 % | -4.7 % |
| steals | **ok** | 76 | 4.11 (+2.88…+4.99) | +89.2 % | -0.5 % |
| threes | **osäker** | 112 | 0.79 (-0.03…+1.85) | +51.9 % | +22.6 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 20 | 4.54 | +4.7 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 178 | 2.53 | +6.4 % |
| spel | borttagen | 24 | 4.00 | -29.2 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 496 | 1.22 | -1.2 % |
| skugga | borttagen | 103 | 1.90 | -0.4 % |
| skugga | flyttad linje (för oss) | 48 | 5.77 | -12.0 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 63 | -0.82 | -0.7 % |
| modelltest | borttagen | 13 | -0.43 | -37.1 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 2 | +5.0 % |
| pra | **insufficient_data** | 0.3072 / 0.2712 (4) | – | 0.13 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 2 | -100.0 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 5 | +33.0 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 70 | 0.2538 | 0.2544 | 0.2914 | -0.0020…+0.0000 |
| p_modell_min | 70 | 0.2995 | 0.2544 | 0.2914 | +0.0306…+0.0587 |
| p_faktorer | 70 | 0.2548 | 0.2544 | 0.2914 | -0.0001…+0.0010 |
| p_faktorer_ra | 70 | 0.2990 | 0.2544 | 0.2914 | +0.0164…+0.0530 |
| p_betyg | 70 | 0.2547 | 0.2544 | 0.2914 | -0.0015…+0.0008 |
| p_betyg_ra | 70 | 0.2827 | 0.2544 | 0.2914 | +0.0120…+0.0326 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 13 | -8.8 % | 5.46 |
| 2.00–2.50 | 10 | +31.0 % | 2.82 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
