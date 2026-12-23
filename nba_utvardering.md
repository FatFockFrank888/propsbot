# NBA – utvärdering på framåtriktad data (2026-12-23T17:09:57+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 26 | 26 | 22 | 8 | 19 | +10.8 % | +22.0 % | 5.0 | 4.02 (+1.95…+5.61) | 4.41 | 0.70 | +80.0 % | 2.10 | – |
| spel | 173 | 173 | 64 | 10 | 149 | +5.0 % | +6.5 % | 14.7 | 2.73 (+2.44…+3.22) | 2.52 | 0.86 | +75.8 % | 1.55 | – |
| skugga | 578 | 578 | 78 | 10 | 499 | +2.6 % | +3.3 % | 16.0 | 1.36 (+1.07…+1.70) | 1.28 | 0.80 | +71.0 % | 1.88 | – |
| modelltest | 68 | 68 | 13 | 2 | 66 | -6.8 % | -7.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2905 / 0.2533 (66) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 136 | 1.59 (+0.74…+1.67) | +67.5 % | -6.3 % |
| blocks | **ok** | 50 | 5.76 (+5.10…+7.18) | +95.3 % | +5.1 % |
| pa | **osäker** | 39 | 0.70 (-1.17…+1.59) | +65.6 % | +27.7 % |
| points | **ok** | 154 | 1.91 (+1.30…+2.92) | +79.4 % | +2.9 % |
| pr | **osäker** | 44 | 1.42 (-0.75…+2.14) | +67.5 % | +1.7 % |
| pra | **osäker** | 20 | 1.24 (-0.18…+2.22) | +57.9 % | -11.6 % |
| ra | **ok** | 64 | 1.19 (+0.84…+1.86) | +77.0 % | -17.3 % |
| rebounds | **osäker** | 113 | 1.00 (-0.06…+1.58) | +72.5 % | +4.3 % |
| steals | **ok** | 64 | 3.69 (+2.73…+4.09) | +85.2 % | +10.6 % |
| threes | **osäker** | 93 | 0.28 (-0.16…+1.10) | +50.6 % | +22.4 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 14 | 4.41 | -4.4 % |
| live | borttagen | 6 | 3.09 | +53.2 % |
| spel | ? | 130 | 2.50 | +7.4 % |
| spel | borttagen | 19 | 4.49 | -19.2 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 387 | 1.15 | +3.8 % |
| skugga | borttagen | 83 | 1.81 | +3.4 % |
| skugga | flyttad linje (för oss) | 36 | 5.46 | -17.1 % |
| skugga | flyttad linje (mot oss) | 11 | -7.92 | +16.1 % |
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
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 6 | -14.8 % |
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
| 1.60–2.00 | 10 | +2.0 % | 5.35 |
| 2.00–2.50 | 9 | +20.6 % | 2.68 |
| 2.50–3.00 | 0 | – | – |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
