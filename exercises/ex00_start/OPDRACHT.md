# Eerste opdracht met Copilot in VS Code

Na de gezamenlijke setup werk je in een duo op één laptop, zodat jullie de AI credits van Copilot Free delen. Wissel halverwege wie typt. Vanochtend zijn er geen scores of claims.

Open je eigen fork via **File → Open Folder**. Open Copilot Chat en kies **Interactive**.
Houd handmatige goedkeuringen aan. Bekijk voorgestelde commando's vóór je ze toestaat.
Een prompt met “alleen lezen” is geen sandbox; controleer dat de database read-only wordt geopend.

Geef deze opdracht:

> Onderzoek `data/warmtewinkel.db`. Hoeveel orders zijn geannuleerd? Gebruik alleen leestoegang en wijzig geen bestanden. Toon de uitgevoerde SQL-query en het resultaat. Kun je de database niet openen? Meld dat.

Vergelijk daarna met een ander duo:

1. Hebben jullie hetzelfde getal en dezelfde query?
2. Waar zie je het resultaat van de tool die de query uitvoerde?
3. Welke aanname of toestemming heb jij beoordeeld?

Typ tot slot `git status` in de terminal van VS Code (*Terminal → New Terminal*). Je vroeg de agent niets te wijzigen: klopt dat? Een prompt is een verzoek; git toont zichtbare bestandswijzigingen. Een schone status bewijst niet dat er niets gelezen of verstuurd is.

Schrijf één gewoonte op die je voortaan gebruikt. Bijvoorbeeld: eerst ontbrekende context laten benoemen, of altijd de uitgevoerde query bekijken.

**Uitwijk:** werk samen op een laptop waarop Copilot werkt. Als er geen agent beschikbaar is, open `traces/ex03_voorbeeld_trace.md` en wijs vraag, tool, uitvoering en resultaat aan. Dat is een leesopdracht, geen live uitgevoerde agenttaak.
