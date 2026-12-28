# NBA – utvärdering på framåtriktad data (2026-12-28T01:30:03+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 32 | 32 | 28 | 10 | 29 | +15.3 % | +18.9 % | 5.0 | 3.52 (+1.52…+4.98) | 3.64 | 0.78 | +81.2 % | 2.41 | – |
| spel | 250 | 250 | 87 | 13 | 229 | +2.0 % | +2.3 % | 15.4 | 2.63 (+2.28…+3.00) | 2.47 | 0.88 | +75.2 % | 1.51 | – |
| skugga | 845 | 845 | 104 | 13 | 742 | -2.4 % | -1.6 % | 37.7 | 1.45 (+1.19…+1.75) | 1.33 | 0.81 | +71.5 % | 1.93 | – |
| modelltest | 129 | 129 | 29 | 5 | 121 | -3.2 % | -3.1 % | 12.1 | -0.87 (-1.43…+0.14) | -0.60 | 0.78 | +36.4 % | 0.79 | 0.2869 / 0.2526 (121) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 185 | 1.26 (+0.40…+1.32) | +64.1 % | -14.3 % |
| blocks | **ok** | 70 | 5.20 (+4.52…+6.43) | +95.7 % | +16.7 % |
| pa | **osäker** | 54 | 1.65 (-0.12…+1.85) | +74.1 % | +9.0 % |
| points | **ok** | 218 | 1.90 (+1.38…+2.48) | +79.0 % | -1.2 % |
| pr | **ok** | 86 | 1.69 (+0.43…+2.24) | +74.4 % | -4.8 % |
| pra | **ok** | 27 | 1.60 (+0.81…+2.40) | +66.7 % | +3.4 % |
| ra | **ok** | 92 | 1.08 (+0.65…+1.66) | +72.5 % | -9.2 % |
| rebounds | **ok** | 180 | 1.11 (+0.47…+1.86) | +73.0 % | -3.3 % |
| steals | **ok** | 83 | 4.22 (+3.05…+4.97) | +90.2 % | -2.3 % |
| threes | **osäker** | 132 | 0.38 (-0.49…+1.42) | +49.6 % | +15.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 25 | 3.64 | +12.0 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 215 | 2.46 | +5.8 % |
| spel | borttagen | 27 | 4.05 | -35.4 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 628 | 1.17 | -3.2 % |
| skugga | borttagen | 130 | 1.87 | -0.3 % |
| skugga | flyttad linje (för oss) | 55 | 5.87 | -1.4 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 98 | -0.47 | +4.3 % |
| modelltest | borttagen | 26 | -1.35 | -28.7 % |
| modelltest | flyttad linje (för oss) | 2 | 0.07 | +89.0 % |
| modelltest | flyttad linje (mot oss) | 3 | -10.33 | -100.0 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2306 / 0.2449 (4) | -0.0803…+0.0146 | 3.85 (+1.44…+4.62) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 2 | +98.5 % |
| pr | **insufficient_data** | – | – | – (–) | 3 | -30.0 % |
| pra | **shadow** | 0.2862 / 0.2522 (52) | – | -1.54 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 6 | +42.8 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 1 marknader: pra 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 121 | 0.2525 | 0.2526 | 0.2869 | -0.0013…+0.0018 |
| p_modell_min | 121 | 0.2925 | 0.2526 | 0.2869 | -0.0005…+0.0697 |
| p_faktorer | 121 | 0.2525 | 0.2526 | 0.2869 | -0.0020…+0.0010 |
| p_faktorer_ra | 121 | 0.2800 | 0.2526 | 0.2869 | -0.0179…+0.0488 |
| p_betyg | 121 | 0.2526 | 0.2526 | 0.2869 | -0.0016…+0.0010 |
| p_betyg_ra | 121 | 0.2776 | 0.2526 | 0.2869 | -0.0074…+0.0474 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 15 | +4.5 % | 3.95 |
| 2.00–2.50 | 12 | +26.2 % | 2.92 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
