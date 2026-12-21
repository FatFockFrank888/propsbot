# NBA – utvärdering på framåtriktad data (2026-12-21T19:03:49+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 19 | 19 | 15 | 6 | 18 | +7.7 % | +18.7 % | 5.0 | 3.89 (+1.58…+5.46) | 4.26 | 0.68 | +78.9 % | 2.21 | – |
| spel | 129 | 129 | 44 | 8 | 120 | +15.2 % | +18.4 % | 7.2 | 2.77 (+2.44…+3.38) | 2.71 | 0.87 | +77.2 % | 1.50 | – |
| skugga | 454 | 454 | 61 | 8 | 399 | +1.0 % | +1.9 % | 13.7 | 1.27 (+0.94…+1.65) | 1.24 | 0.83 | +70.5 % | 1.79 | – |
| modelltest | 68 | 68 | 13 | 2 | 66 | -6.8 % | -7.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 101 | 1.52 (+0.68…+1.79) | +69.9 % | +2.9 % |
| blocks | **ok** | 36 | 5.69 (+4.60…+7.15) | +94.4 % | +25.5 % |
| pa | **osäker** | 29 | 1.46 (-0.60…+1.82) | +70.8 % | +20.6 % |
| points | **ok** | 129 | 1.65 (+1.21…+3.03) | +78.6 % | +2.5 % |
| pr | **osäker** | 35 | 1.39 (-0.72…+2.56) | +67.6 % | -3.1 % |
| pra | **osäker** | 17 | 1.53 (-0.27…+2.30) | +62.5 % | -18.6 % |
| ra | **ok** | 51 | 0.96 (+0.81…+2.28) | +73.3 % | -18.8 % |
| rebounds | **osäker** | 86 | 0.77 (-0.46…+1.35) | +72.7 % | -0.5 % |
| steals | **ok** | 46 | 3.64 (+2.56…+4.18) | +81.8 % | +11.0 % |
| threes | **osäker** | 72 | 0.42 (-0.05…+1.33) | +50.7 % | +18.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 13 | 4.26 | -9.8 % |
| live | borttagen | 6 | 3.09 | +53.2 % |
| spel | ? | 105 | 2.68 | +16.9 % |
| spel | borttagen | 15 | 4.37 | -4.2 % |
| spel | flyttad linje (för oss) | 1 | 11.54 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 317 | 1.10 | +3.3 % |
| skugga | borttagen | 59 | 1.91 | +1.8 % |
| skugga | flyttad linje (för oss) | 28 | 5.19 | -30.0 % |
| skugga | flyttad linje (mot oss) | 9 | -9.32 | +4.6 % |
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
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 4 | +10.0 % |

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
| 2.00–2.50 | 9 | +20.6 % | 2.68 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
