# Modellen, gegevens en controle in dezelfde app

Alles gebeurt met Copilot in VS Code. Geen losse modelaccounts of API-sleutels. Copilot kiest het model zelf via Copilot Fusion; jullie kiezen geen model. Werk in duo's op één laptop, zodat de AI credits van Copilot Free genoeg zijn.

De hoofdopdracht van blok 2 is **versie 1 van jullie product**: zie [`exercises/product/PRODUCT.md`](../product/PRODUCT.md). De twee oefeningen hieronder zijn bouwstenen daarvoor. Gebruik ze als je het principe eerst los wilt zien, of als naslag.

## Waar gaat mijn CSV heen?

Alle namen en adressen in `klanten_synthetisch.csv` zijn verzonnen. Gebruik nooit echte klantbestanden in deze oefening.

1. Bekijk de kolommen. De taak is omzet per maand berekenen, zonder geannuleerde orders. Welke kolommen zijn daarvoor nodig?
2. Draai zelf in de terminal, dus eerst buiten Copilot:

   ```bash
   uv run exercises/ex02_context/data_flow.py --mode schema
   uv run exercises/ex02_context/data_flow.py --mode rows
   uv run exercises/ex02_context/data_flow.py --mode aggregate
   ```

   Vergelijk de drie mogelijke payloads. Het script verstuurt niets. Schema's en totalen kunnen bij echte klanten ook vertrouwelijk zijn.
3. Laat Copilot nu **alleen** het aggregate-commando uitvoeren. Bekijk de terminaluitvoer die de agent terugkrijgt. Dat zijn de maandtotalen, niet de namen. Als je een cloudagent uitvoer laat lezen, kan die uitvoer naar de provider gaan, ook al blijft het CSV-bestand lokaal. Een prompt die verder lezen verbiedt is geen technische toegangslimiet.
4. Spreek af: wie verwerkt dit, wat wordt bewaard, wordt het voor training gebruikt en wie kan erbij? Welke extra afspraken en technische grenzen zijn nodig voor echte klantdata?

Zelf controleren: januari = 150,50; februari = 250,00. Een aggregate is niet automatisch anoniem. Kleine groepen en koppelingen kunnen personen herkenbaar maken.

## JSON laten maken en onafhankelijk controleren

Geef Copilot de synthetische tickettekst: **“Mijn bestelling is niet aangekomen. Kunnen jullie de leverdatum controleren?”** Vraag alleen een JSON-object met `category`, `urgency`, `sentiment`. Toegestane waarden staan in `validate_json.py`. Laat het antwoord opslaan in `ticket-label.json` in je eigen fork, zonder de validator te wijzigen.

```bash
uv run exercises/ex02_context/validate_json.py ticket-label.json
```

Lees het ticket zelf: past de categorie? Moet urgentie laag of middel zijn, en volgens welke afspraak? Er is geen verborgen enig juist sentiment. Vormvalidatie en inhoudelijke beoordeling zijn verschillende controles. Probeer ook expres een verkeerd label en een JSON-lijst: wordt de fout zichtbaar? Bekijk daarna `git diff` en `git status`.

