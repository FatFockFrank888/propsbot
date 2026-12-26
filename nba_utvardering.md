# NBA – utvärdering på framåtriktad data (2026-12-26T06:26:55+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 29 | 29 | 25 | 9 | 27 | +9.7 % | +13.6 % | 5.0 | 4.05 (+2.37…+5.26) | 4.35 | 0.76 | +86.2 % | 2.76 | – |
| spel | 219 | 219 | 74 | 11 | 211 | +2.5 % | +2.2 % | 15.4 | 2.62 (+2.23…+3.01) | 2.50 | 0.88 | +74.0 % | 1.46 | – |
| skugga | 698 | 698 | 86 | 12 | 667 | -2.0 % | -1.4 % | 29.1 | 1.44 (+1.15…+1.76) | 1.30 | 0.81 | +71.2 % | 1.96 | – |
| modelltest | 101 | 101 | 19 | 4 | 89 | -7.0 % | -7.2 % | 9.3 | -1.16 (-1.85…-0.69) | -1.06 | 0.80 | +33.3 % | 0.74 | 0.3000 / 0.2540 (89) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 158 | 1.25 (+0.32…+1.40) | +63.1 % | -12.5 % |
| blocks | **ok** | 59 | 5.42 (+4.80…+6.72) | +96.6 % | +13.1 % |
| pa | **osäker** | 48 | 1.64 (-0.33…+1.91) | +72.9 % | +14.6 % |
| points | **ok** | 181 | 1.86 (+1.34…+2.62) | +77.9 % | -0.3 % |
| pr | **ok** | 66 | 1.74 (+0.16…+2.35) | +75.8 % | -7.3 % |
| pra | **ok** | 24 | 1.44 (+0.30…+2.26) | +62.5 % | +3.5 % |
| ra | **ok** | 78 | 1.23 (+0.98…+1.82) | +76.3 % | -12.5 % |
| rebounds | **ok** | 140 | 0.90 (+0.11…+1.40) | +70.7 % | -6.6 % |
| steals | **ok** | 77 | 4.13 (+2.98…+4.97) | +89.6 % | -0.7 % |
| threes | **osäker** | 115 | 0.63 (-0.21…+1.74) | +51.3 % | +20.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 22 | 4.35 | +4.5 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 190 | 2.48 | +6.2 % |
| spel | borttagen | 25 | 3.82 | -32.5 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 524 | 1.18 | -2.2 % |
| skugga | borttagen | 110 | 1.87 | +0.8 % |
| skugga | flyttad linje (för oss) | 48 | 5.77 | -9.9 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 77 | -0.90 | +2.9 % |
| modelltest | borttagen | 19 | -1.07 | -50.6 % |
| modelltest | flyttad linje (för oss) | 1 | -1.52 | +83.0 % |
| modelltest | flyttad linje (mot oss) | 2 | -11.92 | -100.0 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2777 / 0.2613 (2) | – | 2.57 (–) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 3 | -30.0 % |
| pra | **insufficient_data** | 0.3289 / 0.2554 (22) | – | -2.19 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 5 | +33.0 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 89 | 0.2532 | 0.2540 | 0.3000 | -0.0021…+0.0000 |
| p_modell_min | 89 | 0.3082 | 0.2540 | 0.3000 | +0.0306…+0.0814 |
| p_faktorer | 89 | 0.2546 | 0.2540 | 0.3000 | -0.0001…+0.0010 |
| p_faktorer_ra | 89 | 0.2988 | 0.2540 | 0.3000 | +0.0397…+0.0530 |
| p_betyg | 89 | 0.2546 | 0.2540 | 0.3000 | +0.0001…+0.0009 |
| p_betyg_ra | 89 | 0.2892 | 0.2540 | 0.3000 | +0.0261…+0.0519 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 13 | -8.8 % | 5.12 |
| 2.00–2.50 | 12 | +26.2 % | 2.92 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
