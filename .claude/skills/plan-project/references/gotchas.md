# Gotchas (lägg till en rad varje gång ett val blev fel)

- 2026-12-12: `scout`-agenter nås bara av repon som är kopplade till sessionen (annars HTTP 403). Koppla med `add_repo` först, eller läs raw.githubusercontent.com.
- 2026-12-12: Befintliga projekts CLAUDE.md kan vara föråldrad (Tracky: "inget remote", "203 tester"). Verifiera mot git/tester innan den citeras i spec.
- 2026-12-12: Plugin-inställningar i `.claude/settings.json` ignoreras tills mappen godkänts som betrodd. `extraKnownMarketplaces`-nyckeln måste vara marketplacens eget `name`.
- 2026-12-12: En stack med autonomi (ship/auto-PR/merge) krockar med projektens egna push- och godkännanderegler. Stäng av.
- 2026-12-12: `a`-stacken är inte bekräftad. Föreslå den inte.
- Molnsessioner når inte lokala mappar som Remote Control-listar (not_available). Starta session i bridge-miljön eller lägg projektet på GitHub.
