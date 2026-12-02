# Creatieve sprint

Gebruik **Copilot in VS Code**. Werk alleen, in een duo of in één trio. Wissel in een duo halverwege de rollen: één bedient Copilot, de ander reviewt.

Eerst afbakenen, dan bouwen, en tot slot controleren en de demo voorbereiden. Begin met een opdrachtkaart; eindig met één werkend onderdeel en bewijs.

| Basis | Opdracht | Bewijs |
| --- | --- | --- |
| Product (standaard) | Maak jullie product uit [`exercises/product/PRODUCT.md`](../product/PRODUCT.md) af voor je publiek. Eén uitbreiding per keer, met een opdrachtkaart. | Testvragen-tabel van versie 1 tot nu, plus één onafhankelijke controle. |
| Data | Laat Copilot een kleine SQL- of Python-pipeline schrijven die orders per maand aggregeert of datakwaliteit controleert. Gebruik gewone code en de bestaande oefendata; geen extra model-API. | Sluit aantallen of bedragen aan op de bron, rekening houdend met filters en groepering; controleer een steekproef. |
| Skills | Vind op skills.sh een skill voor je werk, beoordeel en gebruik hem. Pas hem zo nodig aan; zelf schrijven is extra. | Collega bevestigt één resultaat en noemt één beperking. |
| Shipper | Maak een kleine HTML-rapportage. Gebruik de UI-reviewskill en laat één wijziging controleren. Publiceren via Pages is extra. | Werkende lokale pagina, bevestigde reviewbevinding en test of controle. |

## Extra keuzes

Alleen als je basis werkt: een kleine read-only MCP-tool; RAG verbeteren met de bestaande `ex07_rag`-startcode; of een prompt-injection onderzoeken. Kies één kleine wijziging, geen compleet systeem.

Red team: alleen op oefenmateriaal, met medeweten van de collega. Gebruik een wegwerpkopie `data/scratch_*.db`. Een aanval telt pas met uitleg en een geteste verdediging. Beoordeel agentgedrag en technische begrenzing apart.

## Demo en eindcheck

Drie demo's: twee duo's en één trio voor zeven deelnemers. Per demo kort resultaat en bewijs, daarna één vraag. Ook een onvoltooid resultaat met een goede analyse is welkom.

Laat bij het product zien voor wie het is, welke testvragen beter werden en door welke stap.

Iedereen kan individueel aanwijzen:

1. Het acceptatiecriterium.
2. Een onafhankelijke controle.
3. Hoe je de wijziging terugdraait.

Bij de productie-review noteer je de drie belangrijkste ontbrekende stappen.
