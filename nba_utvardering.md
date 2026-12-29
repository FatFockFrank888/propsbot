# NBA – utvärdering på framåtriktad data (2026-12-29T01:13:20+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 32 | 32 | 28 | 10 | 31 | +7.8 % | +12.0 % | 5.0 | 3.52 (+1.52…+4.98) | 3.64 | 0.78 | +81.2 % | 2.41 | – |
| spel | 257 | 257 | 91 | 14 | 246 | +1.7 % | +1.8 % | 16.7 | 2.61 (+2.26…+2.98) | 2.46 | 0.88 | +75.4 % | 1.53 | – |
| skugga | 875 | 875 | 108 | 14 | 823 | -1.6 % | -0.8 % | 37.7 | 1.44 (+1.17…+1.72) | 1.31 | 0.82 | +71.5 % | 1.90 | – |
| modelltest | 129 | 129 | 29 | 5 | 125 | -1.9 % | -2.1 % | 12.1 | -0.87 (-1.47…+0.21) | -0.60 | 0.78 | +36.4 % | 0.79 | 0.2859 / 0.2516 (125) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 188 | 1.28 (+0.44…+1.33) | +64.5 % | -12.2 % |
| blocks | **ok** | 72 | 5.18 (+4.51…+6.38) | +95.8 % | +15.8 % |
| pa | **osäker** | 56 | 1.62 (-0.03…+1.79) | +74.5 % | +10.4 % |
| points | **ok** | 230 | 1.88 (+1.35…+2.40) | +78.5 % | +0.2 % |
| pr | **ok** | 89 | 1.70 (+0.55…+2.27) | +74.7 % | -4.4 % |
| pra | **ok** | 27 | 1.60 (+0.74…+2.39) | +66.7 % | -0.7 % |
| ra | **ok** | 95 | 1.00 (+0.46…+1.58) | +71.6 % | -9.6 % |
| rebounds | **ok** | 185 | 1.05 (+0.45…+1.77) | +72.0 % | -3.3 % |
| steals | **ok** | 84 | 4.29 (+3.12…+5.10) | +90.5 % | +0.6 % |
| threes | **osäker** | 138 | 0.41 (-0.41…+1.44) | +51.5 % | +13.2 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 25 | 3.64 | +3.1 % |
| live | borttagen | 7 | 3.11 | +27.7 % |
| spel | ? | 221 | 2.44 | +4.8 % |
| spel | borttagen | 27 | 4.05 | -30.4 % |
| spel | flyttad linje (för oss) | 2 | 13.16 | +77.0 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 657 | 1.16 | -2.4 % |
| skugga | borttagen | 132 | 1.84 | +0.6 % |
| skugga | flyttad linje (för oss) | 57 | 5.87 | -0.2 % |
| skugga | flyttad linje (mot oss) | 14 | -7.15 | +16.1 % |
| modelltest | ? | 98 | -0.47 | +5.6 % |
| modelltest | borttagen | 26 | -1.35 | -28.7 % |
| modelltest | flyttad linje (för oss) | 2 | 0.07 | +89.0 % |
| modelltest | flyttad linje (mot oss) | 3 | -10.33 | -100.0 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.2727 / 0.2564 (24) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2432 / 0.2340 (8) | +0.0041…+0.0146 | 3.85 (+1.44…+4.62) | 4 | +107.8 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| points | **insufficient_data** | – | – | – (–) | 2 | +98.5 % |
| pr | **insufficient_data** | – | – | – (–) | 3 | -30.0 % |
| pra | **shadow** | 0.2862 / 0.2522 (52) | – | -1.54 (–) | 0 | – |
| ra | **insufficient_data** | 0.3073 / 0.2326 (16) | – | -1.41 (–) | 3 | -31.7 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 10 | -32.3 % |
| threes | **insufficient_data** | 0.3064 / 0.2589 (20) | – | -1.40 (–) | 8 | +7.1 % |

p för validering (max av Brier- och CLV-p) – Benjamini–Hochberg q = 0.1 över 1 marknader: pra 1.000

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 125 | 0.2518 | 0.2516 | 0.2859 | -0.0012…+0.0026 |
| p_modell_min | 125 | 0.2913 | 0.2516 | 0.2859 | +0.0022…+0.0668 |
| p_faktorer | 125 | 0.2515 | 0.2516 | 0.2859 | -0.0020…+0.0009 |
| p_faktorer_ra | 125 | 0.2779 | 0.2516 | 0.2859 | -0.0176…+0.0478 |
| p_betyg | 125 | 0.2517 | 0.2516 | 0.2859 | -0.0014…+0.0010 |
| p_betyg_ra | 125 | 0.2767 | 0.2516 | 0.2859 | -0.0054…+0.0474 |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 17 | -7.8 % | 3.95 |
| 2.00–2.50 | 12 | +26.2 % | 2.92 |
| 2.50–3.00 | 2 | +30.0 % | 3.88 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
