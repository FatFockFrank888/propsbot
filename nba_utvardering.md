# NBA – utvärdering på framåtriktad data (2026-12-19T23:45:39+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 18 | 18 | 14 | 5 | 16 | -5.0 % | +8.7 % | 5.0 | 4.14 (+1.88…+5.72) | 4.76 | 0.71 | +82.4 % | 2.12 | – |
| spel | 104 | 104 | 33 | 6 | 96 | +13.6 % | +13.6 % | 7.2 | 2.85 (+2.48…+3.73) | 2.85 | 0.87 | +77.8 % | 1.44 | – |
| skugga | 323 | 323 | 41 | 6 | 282 | +2.0 % | +2.9 % | 12.8 | 1.41 (+1.17…+1.97) | 1.29 | 0.83 | +71.0 % | 1.79 | – |
| modelltest | 68 | 68 | 13 | 2 | 66 | -6.8 % | -7.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 73 | 1.58 (+0.57…+1.94) | +71.0 % | -7.8 % |
| blocks | **ok** | 33 | 5.92 (+5.35…+7.55) | +93.9 % | +24.2 % |
| pa | **osäker** | 23 | 1.43 (-1.18…+1.84) | +68.2 % | +24.2 % |
| points | **ok** | 87 | 1.83 (+1.27…+4.11) | +81.0 % | +5.3 % |
| pr | **osäker** | 28 | 1.16 (-1.63…+2.86) | +61.5 % | -5.0 % |
| pra | **osäker** | 13 | 1.02 (-1.73…+1.34) | +63.6 % | -44.6 % |
| ra | **ok** | 37 | 1.10 (+0.72…+2.88) | +76.5 % | -28.2 % |
| rebounds | **osäker** | 61 | 0.94 (-1.11…+1.53) | +73.7 % | +3.3 % |
| steals | **ok** | 42 | 3.69 (+2.56…+4.18) | +81.0 % | +16.4 % |
| threes | **osäker** | 48 | 0.28 (-0.41…+1.09) | +47.8 % | +30.0 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 12 | 4.76 | -19.9 % |
| live | borttagen | 5 | 2.66 | +39.8 % |
| spel | ? | 85 | 2.92 | +16.8 % |
| spel | borttagen | 12 | 4.34 | -14.9 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 233 | 1.14 | +6.7 % |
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
