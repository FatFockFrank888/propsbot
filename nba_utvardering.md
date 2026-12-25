# NBA – utvärdering på framåtriktad data (2026-12-25T19:15:01+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 27 | 27 | 23 | 9 | 25 | +10.2 % | +15.1 % | 5.0 | 4.29 (+2.51…+5.49) | 4.73 | 0.73 | +84.6 % | 2.72 | – |
| spel | 213 | 213 | 74 | 11 | 196 | +4.0 % | +4.5 % | 15.4 | 2.69 (+2.37…+3.03) | 2.55 | 0.87 | +74.0 % | 1.49 | – |
| skugga | 688 | 688 | 84 | 11 | 622 | -1.2 % | -0.5 % | 25.4 | 1.46 (+1.15…+1.79) | 1.32 | 0.81 | +70.9 % | 1.97 | – |
| modelltest | 94 | 94 | 18 | 3 | 66 | -6.8 % | -7.3 % | 9.3 | -0.93 (-2.30…-0.69) | -1.05 | 0.82 | +33.3 % | 0.97 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 156 | 1.29 (+0.42…+1.40) | +63.2 % | -12.7 % |
| blocks | **ok** | 57 | 5.52 (+4.84…+6.88) | +96.4 % | +13.2 % |
| pa | **osäker** | 47 | 1.42 (-0.76…+1.54) | +68.3 % | +12.1 % |
| points | **ok** | 179 | 1.94 (+1.32…+2.68) | +78.4 % | +2.2 % |
| pr | **osäker** | 64 | 1.71 (-0.05…+2.35) | +75.0 % | -5.8 % |
| pra | **ok** | 24 | 1.40 (+0.35…+2.24) | +60.9 % | +3.0 % |
| ra | **ok** | 75 | 1.14 (+0.89…+1.85) | +75.4 % | -16.3 % |
| rebounds | **ok** | 138 | 0.89 (+0.12…+1.45) | +70.2 % | -4.6 % |
| steals | **ok** | 76 | 4.11 (+2.87…+4.99) | +89.2 % | -0.5 % |
| threes | **osäker** | 112 | 0.79 (-0.02…+1.85) | +51.9 % | +25.1 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 19 | 4.73 | +4.7 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 176 | 2.53 | +7.6 % |
| spel | borttagen | 24 | 4.00 | -29.2 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 488 | 1.20 | -0.8 % |
| skugga | borttagen | 102 | 1.90 | -0.4 % |
| skugga | flyttad linje (för oss) | 47 | 5.84 | -12.0 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 59 | -1.05 | -0.8 % |
| modelltest | borttagen | 13 | -0.43 | -37.1 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 2 | +5.0 % |
| pra | **insufficient_data** | – | – | -2.30 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 2 | -100.0 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 5 | +33.0 % |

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
| 1.60–2.00 | 13 | -8.8 % | 5.46 |
| 2.00–2.50 | 10 | +31.0 % | 2.98 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
