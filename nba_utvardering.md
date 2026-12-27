# NBA – utvärdering på framåtriktad data (2026-12-27T23:28:42+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 32 | 32 | 28 | 10 | 28 | +12.6 % | +16.1 % | 5.0 | 3.52 (+1.52…+4.98) | 3.64 | 0.78 | +81.2 % | 2.41 | – |
| spel | 245 | 245 | 86 | 13 | 224 | +3.4 % | +3.3 % | 15.4 | 2.65 (+2.29…+3.02) | 2.50 | 0.88 | +74.9 % | 1.52 | – |
| skugga | 828 | 828 | 104 | 13 | 732 | -2.4 % | -1.6 % | 37.7 | 1.50 (+1.23…+1.81) | 1.37 | 0.82 | +71.9 % | 1.95 | – |
| modelltest | 128 | 128 | 28 | 5 | 120 | -2.3 % | -2.7 % | 12.1 | -0.91 (-1.44…-0.03) | -0.65 | 0.77 | +35.9 % | 0.80 | 0.2882 / 0.2530 (120) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 183 | 1.23 (+0.38…+1.33) | +63.6 % | -12.2 % |
| blocks | **ok** | 68 | 5.26 (+4.65…+6.48) | +95.6 % | +18.5 % |
| pa | **osäker** | 53 | 1.64 (-0.17…+1.82) | +73.6 % | +9.0 % |
| points | **ok** | 216 | 1.92 (+1.37…+2.48) | +78.9 % | -2.1 % |
| pr | **ok** | 83 | 1.77 (+0.46…+2.27) | +74.0 % | -7.2 % |
| pra | **ok** | 27 | 1.57 (+0.70…+2.38) | +65.4 % | +3.4 % |
| ra | **ok** | 91 | 1.20 (+1.00…+1.74) | +75.0 % | -9.2 % |
| rebounds | **ok** | 172 | 1.18 (+0.42…+1.98) | +73.6 % | -4.0 % |
| steals | **ok** | 83 | 4.22 (+3.02…+5.00) | +90.2 % | -1.1 % |
| threes | **osäker** | 129 | 0.44 (-0.41…+1.48) | +50.0 % | +16.9 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 25 | 3.64 | +8.5 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 209 | 2.48 | +7.5 % |
| spel | borttagen | 26 | 4.06 | -35.4 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 603 | 1.21 | -2.9 % |
| skugga | borttagen | 122 | 1.94 | -0.3 % |
| skugga | flyttad linje (för oss) | 55 | 5.87 | -4.7 % |
| skugga | flyttad linje (mot oss) | 13 | -7.90 | +16.1 % |
| modelltest | ? | 97 | -0.52 | +5.4 % |
| modelltest | borttagen | 26 | -1.35 | -28.7 % |
| modelltest | flyttad linje (för oss) | 2 | 0.07 | +89.0 % |
| modelltest | flyttad linje (mot oss) | 3 | -10.33 | -100.0 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2652 / 0.2575 (3) | – | 3.77 (+1.44…+4.67) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 1 | +107.0 % |
| pr | **insufficient_data** | – | – | – (–) | 3 | -30.0 % |
| pra | **shadow** | 0.2862 / 0.2522 (52) | – | -1.54 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 6 | +42.8 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 1 marknader: pra 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 120 | 0.2527 | 0.2530 | 0.2882 | -0.0015…+0.0012 |
| p_modell_min | 120 | 0.2938 | 0.2530 | 0.2882 | +0.0054…+0.0690 |
| p_faktorer | 120 | 0.2529 | 0.2530 | 0.2882 | -0.0018…+0.0011 |
| p_faktorer_ra | 120 | 0.2813 | 0.2530 | 0.2882 | -0.0172…+0.0499 |
| p_betyg | 120 | 0.2530 | 0.2530 | 0.2882 | -0.0016…+0.0010 |
| p_betyg_ra | 120 | 0.2786 | 0.2530 | 0.2882 | -0.0071…+0.0496 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 14 | -1.6 % | 3.95 |
| 2.00–2.50 | 12 | +26.2 % | 2.92 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
