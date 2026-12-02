# HOF-grabber (Entropia Universe)

Sparar automatiskt screenshots (2 s före till 4 s efter) när din avatar får en Hall of Fame.
Läser bara `chat.log` och skärmen, rör inte spelet. Allt sparas lokalt (`output_dir`, standard `Pictures\HOF`).

## Installera (Windows)
1. Installera Python 3.10+ (kryssa "Add to PATH").
2. `cd tools\hof_grabber` och `pip install -r requirements.txt`
3. Slå på chat-loggning i spelet och kontrollera sökvägen i `config.json` (`chat_log`).

## Steg att verifiera första gången
1. `python hof_grabber.py --test-capture` – alt-tabba in i spelet inom 5 s. Öppna `HOF\test\01.png`.
   Svart bild = fångsten fungerar inte mot ditt fullscreen-läge (se nedan).
2. `python hof_grabber.py --learn` – skriver ut Globals-rader med ditt namn. Jämför med en riktig HOF-rad;
   om formatet skiljer sig, skicka raden så justerar vi `parser.py`.
3. `python hof_grabber.py` – kör på riktigt, låt stå i bakgrunden.

## Om bilden blir svart
Desktop Duplication (dxcam) klarar vanligt fullscreen men inte alltid äkta exklusivt fullscreen.
Ordning att prova: (1) kör spelet "windowed fullscreen/borderless", (2) stäng av
"Fullscreen optimizations" tvärtom, dvs. låt Windows hantera det (Egenskaper > Kompatibilitet),
(3) reserv: OBS Replay Buffer + obs-websocket (kan byggas om 1–2 inte räcker).

## Triggers
`config.json` → `triggers`: `["hof"]` (standard), lägg till `"ath"` / `"global"` för fler.

## Status
Parser och loggläsare är enhetstestade (`pytest tools/hof_grabber/test_hof.py`). Radformatet och fångsten
är ännu inte verifierade mot riktiga spelet.
