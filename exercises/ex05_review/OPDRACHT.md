# Blok 5: reviewen en herstellen (in duo's)

Een coding agent heeft `revenue.py` geschreven: omzet per klant, inclusief verzendkosten.
Hij meldde: *"Klaar! Alle tests slagen."* Dat klopt:

```bash
uv run pytest exercises/ex05_review -q
```

Commit eerst je huidige stand: `git add -A` en daarna `git commit -m "start blok 5"`. Dan kun je straks terug.
Nieuw met git? Zie het [git-spiekbriefje in de README](../../README.md#git-spiekbriefje).

## 1. Vind de fout

De code werkt, de tests zijn groen, en toch klopt de omzet niet.
Vind de fout en leg in één zin uit **waarom de tests hem niet zien**.

<details><summary>Hint</summary>

Vergelijk het totaal van `revenue.py` met een losse berekening: tel orderregels en verzendkosten
apart op, direct op de tabellen. Kijk daarna naar de testdata: hoeveel orderregels heeft elke order?

</details>

## 2. Schrijf een onafhankelijke test

Schrijf een test die de fout wél vangt, en die niet dezelfde aanname maakt als de code.
Bijvoorbeeld een aansluitcontrole: totale omzet = som van alle orderregels + som van verzendkosten
per order, beide direct uit de echte database berekend.

Draai hem: hij moet nu **rood** zijn.

## 3. Laat de agent het herstellen

Vul eerst een opdrachtkaart in (`exercises/ex04_opdrachtkaart/OPDRACHTKAART.md`) en geef die aan je agent.
Controleer de diff voordat je accepteert. Is je onafhankelijke test nu groen? En de oude tests? Leg de werkende reparatie en test daarna vast in een commit. Anders kan het terugdraaien van de volgende stap ook jouw reparatie meenemen.

## 4. Terugdraaien

Draai na je herstelcommit `uv run exercises/ex05_review/simulate_bad_change.py`. Dit maakt bewust een foutieve wijziging en commit die. Bekijk `git show HEAD`. Wat is er stilletjes veranderd?
Draai het terug:

```bash
git diff                 # wat is er veranderd?
git restore exercises/ex05_review/revenue.py   # nog niet gecommit
git revert <commit>      # wel gecommit; <commit> = de code uit git log --oneline
```

## 5. Je beoordelingsroutine

1. Klopt het getal met een **onafhankelijke** bron?
2. Wat raakt de diff, en klopt dat met wat je vroeg?
3. Wat controleren de tests eigenlijk, en wat niet?
4. Kan ik het terugdraaien?

Groene tests geven alleen zekerheid over wat ze daadwerkelijk controleren.

## 6. Daarna: jullie eigen product

Pas dezelfde vier vragen toe op jullie product. Zie het onderdeel Review in [`exercises/product/PRODUCT.md`](../product/PRODUCT.md): controleer één getal of bewering tegen de bron, schrijf één controle die blijft draaien, en laat een ander duo het product testen.
