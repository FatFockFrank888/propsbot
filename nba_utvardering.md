# NBA – utvärdering på framåtriktad data (2026-12-20T23:43:25+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 19 | 19 | 15 | 6 | 17 | +1.6 % | +15.1 % | 5.0 | 4.20 (+2.11…+5.75) | 4.76 | 0.67 | +83.3 % | 2.31 | – |
| spel | 119 | 119 | 40 | 7 | 105 | +13.3 % | +15.8 % | 7.2 | 2.86 (+2.53…+3.56) | 2.81 | 0.86 | +78.9 % | 1.55 | – |
| skugga | 407 | 407 | 51 | 7 | 323 | +2.2 % | +3.2 % | 13.7 | 1.32 (+0.97…+1.79) | 1.28 | 0.82 | +71.5 % | 1.84 | – |
| modelltest | 68 | 68 | 13 | 2 | 66 | -6.8 % | -7.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 89 | 1.66 (+0.69…+2.01) | +72.8 % | -3.9 % |
| blocks | **ok** | 34 | 5.85 (+5.07…+7.43) | +94.1 % | +26.6 % |
| pa | **osäker** | 24 | 1.46 (-0.60…+1.81) | +70.8 % | +20.6 % |
| points | **ok** | 116 | 1.72 (+1.18…+3.31) | +80.2 % | +8.1 % |
| pr | **osäker** | 34 | 1.33 (-0.98…+2.82) | +66.7 % | +1.6 % |
| pra | **osäker** | 16 | 1.04 (-0.85…+1.59) | +57.1 % | -28.5 % |
| ra | **ok** | 45 | 1.17 (+0.94…+2.42) | +76.7 % | -37.9 % |
| rebounds | **osäker** | 75 | 0.74 (-0.87…+1.36) | +72.5 % | +3.6 % |
| steals | **ok** | 44 | 3.71 (+2.56…+4.18) | +81.4 % | +16.4 % |
| threes | **osäker** | 68 | 0.40 (-0.25…+1.41) | +51.7 % | +24.8 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 12 | 4.76 | -19.9 % |
| live | borttagen | 6 | 3.09 | +53.2 % |
| spel | ? | 96 | 2.78 | +14.4 % |
| spel | borttagen | 15 | 4.37 | +4.5 % |
| spel | flyttad linje (för oss) | 1 | 11.54 | – |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 286 | 1.14 | +6.9 % |
| skugga | borttagen | 53 | 2.08 | -7.8 % |
| skugga | flyttad linje (för oss) | 28 | 5.19 | -28.6 % |
| skugga | flyttad linje (mot oss) | 8 | -10.78 | -13.3 % |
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
| 2.00–2.50 | 8 | +9.1 % | 3.17 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
