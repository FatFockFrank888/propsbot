# formengine shadow-data

Helt separat gren, bara för den nya shadow-motorns (formengine/) loggar.
Skapad separat från `data`-grenen (den skarpa botens data) på användarens
uttryckliga begäran - de två ska inte blandas ihop. Uppdateras av
`.github/workflows/formengine_shadow.yml` var 30:e minut.

## 2026-11-28: rensade felaktig första data

Körning #4 (före rättning av Kambi NBA-sökvägen) samlade in NCAA-collegelag
feltolkade som NBA-spelare (laghandicap-marknader utan over/under-etikett
föll igenom som "over"-spelarprops). Raderna rensades - båda buggarna är
rättade (se formengine/adapters/kambi.py), nästa körning ger riktig data.
