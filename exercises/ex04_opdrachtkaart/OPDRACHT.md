# Opdrachtkaart, projectregels en skills

Gebruik voor alle stappen GitHub Copilot in VS Code. Open de hoofdmap van je fork.

## 1 Een kleine wijziging met een opdrachtkaart

Kies de volgende uitbreiding van jullie product (versie 3 in [`exercises/product/PRODUCT.md`](../product/PRODUCT.md)). Geen product, of wil je eerst los oefenen? Kies dan `tickets_per_week()` met een test, een klein klachtenrapport, of een controle op lege tickets.
Vul `OPDRACHTKAART.md` in of gebruik de builder in het deck. Geef expliciet aan welke bestanden bij de taak horen.

Laat Copilot eerst een plan maken via Plan of `/plan`. Als die optie ontbreekt, gebruik Ask met de relevante bestanden als context. Beoordeel de scope; ga daarna naar Agent om uit te voeren.
Handmatige goedkeuringen blijven aan. Bekijk commando's en wijzigingsvoorstellen; een instructie is geen technische begrenzing.

Werk de kaart uit en vergelijk daarna met je buur: welke aanname moest je verduidelijken? Wat bewijst jouw controle?

## 2 Eén projectregel testen: voor en na

Copilot kent drie plekken voor vaste regels:

| Bestand | Voor wie | Wanneer gebruikt |
|---|---|---|
| `AGENTS.md` in de hoofdmap | Copilot, Codex, Claude Code en andere agents | Afhankelijk van agent, versie en instellingen; controleer loading |
| `.github/copilot-instructions.md` | Alleen Copilot | Altijd in deze repo (chat en agent, niet autocomplete) |
| `.github/instructions/*.instructions.md` met `applyTo` | Alleen Copilot | Alleen als er een bestand van dat type in de context zit |

Voorbeelden: `AGENTS.example.md`, `copilot-instructions.example.md` en `sql.instructions.example.md`.

Kies voor deze eerste vergelijking bij voorkeur de brede `.github/copilot-instructions.md`-regel. Kies je `applyTo`, voeg dan in beide chats hetzelfde passende `.sql`- of `.py`-bestand expliciet als context toe. Alleen een query vragen is niet genoeg.

1. Nieuwe chat in Agent: `Schrijf een SQL-query voor de omzet per maand.` Bewaar het resultaat.
2. Zet één regel in een van de drie bestanden, bijvoorbeeld: *Noem bij elke SQL-query de gebruikte tabellen.*
3. Nieuwe chat, exact dezelfde vraag. Wat veranderde?
4. Bekijk waar mogelijk welke instructiebestanden Copilot als gebruikt toont. Gedrag alleen bewijst niet dat het bestand geladen is.

## 3 Een skill voor jullie product

Volg `SKILLS_BEOORDELEN.md`. We gebruiken gezamenlijk Vercels catalogus **skills.sh**, voegen één skill toe voor GitHub Copilot en passen die toe op `skill_demo.html`.
Kies bij voorkeur een skill die jullie product helpt; de stappen zijn hetzelfde. Geen passende skill gevonden? Gebruik `web-design-guidelines` op `skill_demo.html`.

## 4 Nabespreking

Laat je buur zien: één instructie uit de skill, één bevestigde bevinding, één controle die jij zelf uitvoerde. Noteer wat de skill niet controleert.
