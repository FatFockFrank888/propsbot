# NBA – utvärdering på framåtriktad data (2026-12-21T01:43:34+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 19 | 19 | 15 | 6 | 17 | +1.6 % | +15.1 % | 5.0 | 3.89 (+1.58…+5.46) | 4.26 | 0.68 | +78.9 % | 2.21 | – |
| spel | 123 | 123 | 41 | 7 | 106 | +12.2 % | +15.1 % | 7.2 | 2.79 (+2.46…+3.41) | 2.73 | 0.87 | +77.5 % | 1.48 | – |
| skugga | 412 | 412 | 51 | 7 | 342 | +1.6 % | +2.5 % | 13.7 | 1.31 (+0.97…+1.72) | 1.30 | 0.82 | +71.2 % | 1.80 | – |
| modelltest | 68 | 68 | 13 | 2 | 66 | -6.8 % | -7.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 93 | 1.54 (+0.69…+1.79) | +70.7 % | -4.0 % |
| blocks | **ok** | 36 | 5.74 (+4.69…+7.20) | +94.3 % | +26.6 % |
| pa | **osäker** | 24 | 1.46 (-0.60…+1.82) | +70.8 % | +20.6 % |
| points | **ok** | 117 | 1.75 (+1.22…+3.32) | +80.5 % | +4.0 % |
| pr | **osäker** | 34 | 1.39 (-0.72…+2.56) | +67.6 % | -1.9 % |
| pra | **osäker** | 16 | 1.53 (-0.27…+2.30) | +62.5 % | -28.5 % |
| ra | **ok** | 45 | 0.96 (+0.81…+2.28) | +73.3 % | -31.0 % |
| rebounds | **osäker** | 76 | 0.85 (-0.17…+1.35) | +74.0 % | +6.2 % |
| steals | **ok** | 44 | 3.64 (+2.56…+4.18) | +81.8 % | +16.4 % |
| threes | **osäker** | 69 | 0.34 (-0.09…+1.33) | +50.0 % | +19.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 13 | 4.26 | -19.9 % |
| live | borttagen | 6 | 3.09 | +53.2 % |
| spel | ? | 102 | 2.70 | +13.2 % |
| spel | borttagen | 15 | 4.37 | +4.5 % |
| spel | flyttad linje (för oss) | 1 | 11.54 | – |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 308 | 1.16 | +5.9 % |
| skugga | borttagen | 58 | 1.85 | -5.4 % |
| skugga | flyttad linje (för oss) | 28 | 5.19 | -31.5 % |
| skugga | flyttad linje (mot oss) | 9 | -9.32 | -13.3 % |
| modelltest | ? | 55 | -0.95 | -0.8 % |
| modelltest | borttagen | 13 | -0.43 | -37.1 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 3 | +90.3 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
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
| 2.00–2.50 | 8 | +9.1 % | 2.68 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
