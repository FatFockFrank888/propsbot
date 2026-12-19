# NBA – utvärdering på framåtriktad data (2026-12-19T04:12:02+00:00)

Bara bokförda prognoser (gjorda före matchen). Unika prestationer = spelare × match × marknad.

| Bokföring | Rader | Prestationer | Matcher | Dagar | Avgjorda | ROI flat | ROI modell | Max DD (u) | CLV pe skarp (95 %) | CLV pe skarp verifierad | Verifierad täckning | Slog skarp stängning | CLV pe mot Unibets stängning | Brier modell / marknad (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live | 17 | 17 | 13 | 4 | 14 | -3.9 % | +10.0 % | 4.0 | 4.14 (+1.88…+5.72) | 4.76 | 0.71 | +82.4 % | 2.12 | – |
| spel | 99 | 99 | 30 | 5 | 82 | +11.6 % | +12.1 % | 6.0 | 2.85 (+2.48…+3.73) | 2.85 | 0.87 | +77.8 % | 1.44 | – |
| skugga | 293 | 293 | 37 | 5 | 234 | +2.7 % | +4.0 % | 12.8 | 1.47 (+1.25…+2.21) | 1.37 | 0.83 | +71.3 % | 1.80 | – |
| modelltest | 68 | 68 | 13 | 2 | 50 | -11.2 % | -11.3 % | 9.3 | -0.85 (–) | -0.95 | 0.81 | +33.8 % | 0.98 | 0.2929 / 0.2505 (50) |

## Marknadsstatus för LIVE (marknadsbaserade spel mot skarp stängning)

| Marknad | Status | Spel | CLV pe skarp (95 %) | Slog | ROI flat |
|---|---|---|---|---|---|
| assists | **ok** | 68 | 1.63 (+0.63…+2.06) | +72.1 % | -9.6 % |
| blocks | **ok** | 33 | 5.92 (+5.35…+7.55) | +93.9 % | +36.2 % |
| pa | **osäker** | 22 | 1.43 (-1.18…+1.84) | +68.2 % | +24.2 % |
| points | **ok** | 77 | 1.78 (+1.29…+4.11) | +80.5 % | +3.7 % |
| pr | **osäker** | 23 | 1.40 (-1.90…+3.13) | +65.2 % | +12.6 % |
| pra | **osäker** | 10 | 0.69 (-1.73…+1.34) | +60.0 % | -38.4 % |
| ra | **ok** | 34 | 1.10 (+0.65…+2.89) | +76.5 % | -28.6 % |
| rebounds | **ok** | 55 | 1.19 (+0.47…+1.63) | +74.5 % | +1.5 % |
| steals | **ok** | 42 | 3.69 (+2.56…+4.18) | +81.0 % | +7.5 % |
| threes | **osäker** | 45 | 0.24 (-0.48…+0.98) | +46.7 % | +21.4 % |

## Skarp stängning per status

Verifierad = referensens notering högst 60 min före start. Flyttad linje = vår linje försvann men en närliggande fanns kvar; stängningen omräknad till vår linje. För oss = över + linjen upp / under + linjen ned (pengar på vår sida).

| Bokföring | Status | n | CLV pe skarp | ROI flat |
|---|---|---|---|---|
| live | ? | 12 | 4.76 | -28.5 % |
| live | borttagen | 5 | 2.66 | +86.3 % |
| spel | ? | 85 | 2.92 | +13.4 % |
| spel | borttagen | 12 | 4.34 | -4.3 % |
| spel | flyttad linje (mot oss) | 2 | -9.05 | +8.0 % |
| skugga | ? | 228 | 1.24 | +6.3 % |
| skugga | borttagen | 38 | 1.98 | -9.4 % |
| skugga | flyttad linje (för oss) | 21 | 5.51 | -13.5 % |
| skugga | flyttad linje (mot oss) | 6 | -7.12 | -12.6 % |
| modelltest | ? | 55 | -0.95 | -8.6 % |
| modelltest | borttagen | 13 | -0.43 | -23.1 % |

## Status per marknad

| Marknad | Status | Brier modell / marknad (n) | Skillnad 95 % | CLV pe (95 %) modelltest | LIVE avgjorda | LIVE ROI flat |
|---|---|---|---|---|---|---|
| assists | **insufficient_data** | 0.3080 / 0.2645 (15) | – | -0.61 (–) | 1 | +66.0 % |
| blocks | **insufficient_data** | 0.2668 / 0.2522 (1) | – | 1.44 (–) | 3 | +90.3 % |
| pa | **insufficient_data** | – | – | – (–) | 0 | – |
| pr | **insufficient_data** | – | – | – (–) | 1 | +110.0 % |
| ra | **insufficient_data** | 0.2865 / 0.2276 (13) | – | -1.41 (–) | 2 | -100.0 % |
| steals | **insufficient_data** | 0.2628 / 0.2832 (5) | – | 1.53 (–) | 4 | -57.2 % |
| threes | **insufficient_data** | 0.2951 / 0.2456 (16) | – | -1.40 (–) | 3 | -24.0 % |

## Skuggmodeller (modelltest, samma spel)

| Fält | n | Brier | Brier marknad | Brier nuvarande modell | Skillnad mot marknad 95 % |
|---|---|---|---|---|---|
| p_stack | 50 | 0.2503 | 0.2505 | 0.2929 | – |
| p_modell_min | 50 | 0.3018 | 0.2505 | 0.2929 | – |
| p_faktorer | 50 | 0.2514 | 0.2505 | 0.2929 | – |
| p_faktorer_ra | 50 | 0.3021 | 0.2505 | 0.2929 | – |
| p_betyg | 50 | 0.2515 | 0.2505 | 0.2929 | – |
| p_betyg_ra | 50 | 0.2877 | 0.2505 | 0.2929 | – |

## LIVE per oddsintervall

| Odds | Avgjorda | ROI flat | CLV pe |
|---|---|---|---|
| 1.60–2.00 | 8 | -15.0 % | 5.24 |
| 2.00–2.50 | 6 | +11.0 % | 2.91 |

Status-kriterier och begränsningar: se modulens docstring och GRANSKNING_NBA.md.
