# Stack-rubrik (preliminär – 2026-12-12, baserad på README-läsning, ej testad i projekten)

Status: g, p, m är lästa i repona. **a är obekräftad** – användaren har inte pekat ut vilket repo. Föreslå aldrig a förrän det är bekräftat.

## Stackarna
| Stack | Repo | Verifierat | Installation | Risk |
|---|---|---|---|---|
| **g** | garrytan/gstack | Marketplace = bara installer-plugin; skillsen byggs av `./setup` lokalt (ej versionerbara i repot). Skills för plan/review/QA/ship. Core-10 ≈ 2 200 tokens passivt, hela setet 65 skills. Default-hook blockerar destruktiva Bash-kommandon (bara varning i headless). Opt-in: skill-contracts, routing, gates. | `/plugin marketplace add garrytan/gstack` (kräver Bun) | `/gstack-ship` öppnar PR, `/land-and-deploy` mergar. Kolliderar med direkt-push- och fasgodkännande-regler. Använd bara delmängd: `/review`, `/qa`, `/careful`, `/freeze`. |
| **p** | backnotprop/pstack (spegel av cursor/plugins pstack, Poteto) | 64 skills, mest principer (`prove-it-works`, `explain-the-number`, `fix-root-causes`, `tdd`, `blast-radius`, `interrogate`, `sharpen`, `reframe`). Inga hooks hittade. | `npx skills add backnotprop/pstack` (välj skills, ladda inte alla) | Låg. Kontextkostnad om för många skills väljs. |
| **m** | mayank-io/mstack (primär) | Marketplace `mstack`: `ccimprove` (`make-repeatable`, `surface-usage-patterns`, `clean-permissions`), `dev` (`code-review-iterative`), `think`, m.fl. Hooks i `ccimprove` och `dev`. | `/plugin marketplace add mayank-io/mstack`, sedan `/plugin install ccimprove@mstack` | Hooks finns – läs `plugins/*/hooks/hooks.json` före aktivering. |
| m (alt.) | Mola-maker/mstack | gstack+pstack+superpowers+OMC ihopslagna till 17 skills utan överlapp, `/go`. README på kinesiska. | – | Obevakat läge, auto-PR, `guard-git`-hook. Använd som designförebild, inte som installation i projekt med pengar. |
| **a** | OBEKRÄFTAD | Kandidater (ej lästa): Jctebo/astack, ai-native-engineer/astack, ADWilkinson/astack m.fl. | – | – |

## Beslutsmatris (vilken stack för vilken projekttyp)
| Projekttyp | Primär | Sekundär | Av |
|---|---|---|---|
| Live-kod med pengar/notiser (propsbot, bettmoto) | g (review, guard) | p (bevis, siffror, felsökning) | ship/PR/merge, obevakat |
| Statistik/analys/hypoteser (wave loot, backtester) | p (`prove-it-works`, `explain-the-number`) | – | g:s ship |
| Desktop-/spelverktyg med manuell deploy (Tracky) | p | g (bara review/guard) | ship (deployen ska förbli manuell) |
| Litet dataverktyg + CI (entropia-inventory) | g lätt (review/guard) | – | resten |
| Dokument/guider (entropia) | ingen kodstack | liten faktagranskning vid behov | alla kodstackar |
| Rutiner som upprepas | m (`ccimprove:make-repeatable`) | – | – |

## Tumregler
- En primär per roll. Överlapp (g/p/m review och plan) väljs bort uttryckligen.
- Börja med minsta möjliga uppsättning; lägg till först när en uppgift saknar verktyg.
- Pengar/data som inte får förloras: Opus-granskning före live (projektens egen regel).
