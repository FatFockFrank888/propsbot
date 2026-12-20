# NBA – utvärdering på framåtriktad data (2026-12-20T00:51:54+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 18 | 18 | 14 | 5 | 16 | -5.0 % | +8.7 % | 5.0 | 4.14 (+1.88…+5.72) | 4.76 | 0.71 | +82.4 % | 2.12 | – |
| spel | 105 | 105 | 33 | 6 | 96 | +13.6 % | +13.6 % | 7.2 | 2.77 (+2.29…+3.58) | 2.75 | 0.87 | +77.2 % | 1.45 | – |
| skugga | 325 | 325 | 41 | 6 | 282 | +2.0 % | +2.9 % | 12.8 | 1.44 (+1.21…+2.05) | 1.32 | 0.83 | +71.2 % | 1.83 | – |
| modelltest | 68 | 68 | 13 | 2 | 66 | -6.8 % | -7.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 73 | 1.53 (+0.54…+1.87) | +70.4 % | -7.8 % |
| blocks | **ok** | 33 | 5.92 (+5.26…+7.57) | +93.9 % | +24.2 % |
| pa | **osäker** | 23 | 1.46 (-0.83…+1.84) | +69.6 % | +24.2 % |
| points | **ok** | 88 | 1.81 (+1.28…+3.88) | +80.2 % | +5.3 % |
| pr | **osäker** | 29 | 1.25 (-1.45…+2.79) | +63.0 % | -5.0 % |
| pra | **osäker** | 13 | 1.02 (-1.73…+1.34) | +63.6 % | -44.6 % |
| ra | **ok** | 37 | 1.14 (+0.75…+2.82) | +77.1 % | -28.2 % |
| rebounds | **osäker** | 61 | 0.98 (-0.60…+1.52) | +74.1 % | +3.3 % |
| steals | **ok** | 42 | 3.69 (+2.56…+4.18) | +81.0 % | +16.4 % |
| threes | **osäker** | 49 | 0.28 (-0.41…+1.07) | +47.8 % | +30.0 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 12 | 4.76 | -19.9 % |
| live | borttagen | 5 | 2.66 | +39.8 % |
| spel | ? | 87 | 2.82 | +16.8 % |
| spel | borttagen | 12 | 4.34 | -14.9 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 239 | 1.17 | +6.7 % |
| skugga | borttagen | 42 | 2.05 | -15.6 % |
| skugga | flyttad linje (för oss) | 22 | 5.45 | -22.6 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | -12.6 % |
| modelltest | ? | 55 | -0.95 | -0.8 % |
| modelltest | borttagen | 13 | -0.43 | -37.1 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 3 | +90.3 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 0 | – |
| pr | **insufficient_data** | – | – | – (–) | 2 | +5.0 % |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 2 | -100.0 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 5 | -31.0 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 3 | -24.0 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 66 | 0.2529 | 0.2533 | 0.2905 | – |
| p_modell_min | 66 | 0.2980 | 0.2533 | 0.2905 | – |
| p_faktorer | 66 | 0.2538 | 0.2533 | 0.2905 | – |
| p_faktorer_ra | 66 | 0.2997 | 0.2533 | 0.2905 | – |
| p_betyg | 66 | 0.2538 | 0.2533 | 0.2905 | – |
| p_betyg_ra | 66 | 0.2827 | 0.2533 | 0.2905 | – |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 9 | -5.1 % | 5.24 |
| 2.00–2.50 | 7 | -4.9 % | 2.91 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
