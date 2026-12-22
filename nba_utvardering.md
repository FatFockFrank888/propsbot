# NBA – utvärdering på framåtriktad data (2026-12-22T02:13:43+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 20 | 20 | 16 | 7 | 18 | +7.7 % | +18.7 % | 5.0 | 4.02 (+1.95…+5.61) | 4.41 | 0.70 | +80.0 % | 2.10 | – |
| spel | 145 | 145 | 51 | 8 | 120 | +15.2 % | +18.4 % | 7.2 | 2.75 (+2.46…+3.25) | 2.67 | 0.87 | +77.0 % | 1.46 | – |
| skugga | 482 | 482 | 61 | 8 | 399 | +1.0 % | +1.9 % | 13.7 | 1.33 (+1.03…+1.73) | 1.28 | 0.82 | +70.8 % | 1.82 | – |
| modelltest | 68 | 68 | 13 | 2 | 66 | -6.8 % | -7.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 112 | 1.56 (+0.79…+1.77) | +69.2 % | +2.9 % |
| blocks | **ok** | 42 | 5.69 (+4.91…+7.11) | +95.0 % | +25.5 % |
| pa | **osäker** | 29 | 0.95 (-0.44…+1.82) | +67.9 % | +20.6 % |
| points | **ok** | 133 | 1.91 (+1.33…+3.12) | +79.5 % | +2.5 % |
| pr | **osäker** | 38 | 1.20 (-0.69…+2.30) | +68.4 % | -3.1 % |
| pra | **osäker** | 17 | 1.24 (-0.08…+2.30) | +58.8 % | -18.6 % |
| ra | **ok** | 54 | 1.08 (+0.79…+1.97) | +74.5 % | -18.8 % |
| rebounds | **osäker** | 96 | 0.81 (-0.23…+1.32) | +71.9 % | -0.5 % |
| steals | **ok** | 52 | 3.68 (+2.67…+4.11) | +84.6 % | +11.0 % |
| threes | **osäker** | 74 | 0.33 (-0.22…+1.15) | +49.3 % | +18.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 14 | 4.41 | -9.8 % |
| live | borttagen | 6 | 3.09 | +53.2 % |
| spel | ? | 119 | 2.64 | +16.9 % |
| spel | borttagen | 17 | 4.44 | -4.2 % |
| spel | flyttad linje (för oss) | 1 | 11.54 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 355 | 1.12 | +3.3 % |
| skugga | borttagen | 70 | 1.88 | +1.8 % |
| skugga | flyttad linje (för oss) | 32 | 5.37 | -30.0 % |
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
| 1.60–2.00 | 9 | -5.1 % | 5.35 |
| 2.00–2.50 | 9 | +20.6 % | 2.68 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
