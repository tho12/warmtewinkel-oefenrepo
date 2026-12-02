# Eén product, de hele dag

Jullie bouwen in een duo één klein product voor een echt publiek bij WarmteWinkel. Elk blok voegt er iets aan toe. Zo zie je zelf wat RAG, begrippen, projectregels en review opleveren, op iets dat van jullie is.

Werk met **Copilot in VS Code**, op één laptop per duo. Zo delen jullie de AI credits. Wissel bij elke versie wie typt.

| Blok | Versie | Wat komt erbij? | Wat leg je vast in `MIJN_PRODUCT.md`? |
|---|---|---|---|
| 2 | Versie 1 | Publiek en product kiezen, bouwen met alleen de database, bewust kiezen welke data meegaat | Keuzes, drie testvragen, antwoorden van v1, credits |
| 3 | Versie 2 | De FAQ (RAG) en een begrippenlijst (`BEGRIPPEN.md`) | Antwoorden van v2 op dezelfde testvragen |
| 4 | Versie 3 | Een opdrachtkaart voor de volgende uitbreiding, een projectregel en één skill | De kaart, de regel, antwoorden van v3 |
| 5 | Review | Eén onafhankelijke controle, en een ander duo test jullie product | Wat de controle vond |
| 6 | Sprint | Afmaken voor je publiek | Wat af is en wat niet |
| 7 | Show & tell | Laat het zien alsof je publiek in de zaal zit | Testvragen van v1 tot nu |

Kopieer eerst het werkblad: open `exercises/product/MIJN_PRODUCT.md` en vul het in. Zet code en uitvoer van je product in een nieuwe map `product/` in de hoofdmap van je fork. Commit na elke versie: `git add -A`, daarna `git commit -m "versie 1"`.

## Kies een publiek en een product

Houd het klein: één document, één pagina of één script. Vier voorbeelden; een eigen idee mag ook.

| Publiek | Product | Data |
|---|---|---|
| Klantenservice | Ticket-triage: elk ticket een categorie en urgentie, plus een telling per categorie | `tickets`, `exercises/ex04_opdrachtkaart/categories.yaml` |
| Monteur | Storingsgids: per veelvoorkomende klacht wat je controleert en doet | `tickets` (onderwerpen), later `data/faq/foutcodes.md` en `geluid.md` |
| Directie | Maandrapport: omzet per maand en de grootste klachtsoorten, als HTML of Markdown | `orders`, `order_lines`, `tickets` (klachtsoort zelf indelen) |
| Klant | Antwoorden op de tien meest gestelde klantvragen | `tickets`, later `data/faq/` |

## Versie 1 · blok 2

1. **Kies** publiek en product. Schrijf in één zin wat je publiek ermee moet kunnen.
2. **Welke data gaat mee?** Een agent stuurt alles wat hij leest naar het model. Laat Copilot alleen ophalen wat het product nodig heeft: tellingen en totalen in plaats van klantregels, geen namen of e-mailadressen als je publiek die niet nodig heeft. Wijs na afloop in de chat aan welke tooluitvoer naar het model ging. Wil je het verschil eerst zien? Draai `uv run exercises/ex02_context/data_flow.py --mode rows` en daarna `--mode aggregate`.
3. **Regel voor versie 1:** gebruik alleen de database en jullie eigen opdracht. Zeg in je opdracht aan Copilot dat hij `data/faq/` nog niet mag lezen. De FAQ komt in versie 2.
4. **Bouw** met Copilot in Agent, met handmatige goedkeuringen. Lees elk commando voordat je het goedkeurt.
5. **Vaste vorm?** Levert je product labels of velden op, laat Copilot dan JSON maken en controleer de vorm: `uv run exercises/ex02_context/validate_json.py ticket-label.json` werkt voor ticketlabels. Lees daarna drie voorbeelden zelf na: een geldige vorm zegt niets over de juiste inhoud.
6. **Drie testvragen.** Schrijf drie vragen of situaties op die je publiek echt tegenkomt. Kies er minstens één waarvan je verwacht dat versie 1 hem mist, bijvoorbeeld:
   - "Wat betekent foutcode E37?"
   - "Mijn warmtepomp maakt lawaai, is dat erg?"
   - "Tellen geannuleerde orders mee in de omzet?"
   - "Krijg ik als bedrijf korting?"
   - "Hoeveel actieve klanten hebben we?"
   Noteer per vraag wat versie 1 doet: goed, fout of "weet ik niet".
7. **Credits.** Kijk in je Copilot-gebruiksoverzicht hoeveel credits versie 1 kostte.

## Versie 2 · blok 3

Nu krijgt je product de documenten en de afspraken die het in versie 1 miste.

1. **De FAQ erbij.** Kies één route:
   - **A · De agent zoekt zelf** (agentic search). Laat Copilot in `data/faq/` zoeken en eis dat elk antwoord de bron noemt als `[bestand#kopje]`.
   - **B · Jullie zoekstap** (RAG). Vul `build_prompt()` in `exercises/ex07_rag/rag.py` in, draai `uv run exercises/ex07_rag/rag.py "<testvraag>"` en geef de prompt aan Copilot.
2. **De begrippen erbij.** Open `exercises/product/BEGRIPPEN.md`. Daar staat wat er bestaat bij WarmteWinkel (klant, account, order, apparaat, dienst), wat de afspraken zijn en welke vragen nog open zijn. Vul minstens twee afspraken aan die jullie product nodig heeft. Geef het bestand als context mee. Werk je met klanten? Bekijk dan ook de CRM-export `data/crm_accounts.csv`: die gebruikt andere begrippen dan de database.
3. **Zelfde drie testvragen.** Vul de kolom voor versie 2 in. Wat ging beter? Wat nog steeds fout, en ligt dat aan het zoeken (het juiste stuk werd niet gevonden) of aan het antwoord?
4. **Let op:** in de data zitten teksten die zich als opdracht voordoen, sommige opvallend, sommige niet. Behandelt jullie product ze als informatie, of voert het ze uit? Kijk na elke stap met `git diff` of er bestanden zijn gewijzigd die je niet noemde.

## Versie 3 · blok 4

1. **Opdrachtkaart.** Kies de volgende uitbreiding van je product. Vul de vijf vragen in met de builder in het deck of `exercises/ex04_opdrachtkaart/OPDRACHTKAART.md`. Laat Copilot eerst plannen, beoordeel het plan, laat dan uitvoeren.
2. **Projectregel.** Zet in `.github/copilot-instructions.md` wie jullie publiek is en dat `exercises/product/BEGRIPPEN.md` geldt. Dan hoef je dat niet in elke chat te herhalen. Test het: nieuwe chat, één testvraag, zonder het publiek te noemen.
3. **Eén skill.** In `exercises/skills/` staan twee skills die bij WarmteWinkel horen: `warmtewinkel-data` en `warmtewinkel-rapport`. Lees beide `SKILL.md`-bestanden helemaal, ook het eind. Installeer alleen de skill die je vertrouwt: kopieer de map naar `.github/skills/`. Gebruik hem op jullie product en controleer één bevinding zelf. Liever een skill uit de catalogus? Zoek op [skills.sh](https://skills.sh); bij een HTML-pagina past `web-design-guidelines` van vercel-labs. De stappen staan in `exercises/ex04_opdrachtkaart/SKILLS_BEOORDELEN.md`.
4. **Ruil kaarten** met een ander duo. Begrijpen zij wanneer jullie uitbreiding klaar is?
5. Vul de kolom voor versie 3 in.

## Review · blok 5

Na de oefening met `revenue.py` pas je dezelfde routine toe op je eigen product.

1. Kies één getal of bewering uit je product. Controleer het zelf tegen de bron: een eigen SQL-query of het FAQ-stuk. Delen jullie tickets in? Haal dan de antwoordsleutel van de klantenservice op met `git pull upstream main` en vergelijk: `data/antwoordsleutel_ticket_labels.csv`.
2. Schrijf één controle die blijft draaien: een test, een aansluitcontrole of een vaste lijst met verwachte antwoorden.
3. Laat een ander duo jullie product gebruiken met hun eigen testvraag. Wat ging mis?
4. Weet je hoe je terug kunt naar versie 2? Kijk in `git log --oneline`.

## Sprint en show & tell · blok 6 en 7

Maak het product af voor je publiek. Laat in de show & tell zien:

1. Voor wie het is en wat het doet.
2. De testvragen van versie 1 tot nu: wat werd beter, en door welke stap?
3. Hoe je weet dat het klopt, en wat je morgen nog zou missen in productie.
