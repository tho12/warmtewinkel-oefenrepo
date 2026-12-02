# Begrippen bij WarmteWinkel

Een kleine ontologie: wat bestaat er bij déze klant, wat betekent het, en hoe hangt het samen? Geef dit bestand als context mee aan Copilot. Vul aan wat jullie product nodig heeft. Vind je een afspraak die je niet weet? Schrijf hem op als open vraag; die beantwoordt de klant, niet het model.

## Dingen en relaties

- Een **klant** (`customers`) plaatst **orders** (`orders`).
- Een order bevat **orderregels** (`order_lines`); elke regel is één **product** (`products`).
- Een klant meldt **tickets** (`tickets`); een ticket gaat over één order.
- De klantenservice heeft elk ticket een **label** gegeven: categorie, urgentie en sentiment. Die antwoordsleutel zit niet in jullie database; de trainer deelt hem bij de review (`data/antwoordsleutel_ticket_labels.csv`). Gebruik hem alleen als controle, nooit als invoer.
- Een **account** (`data/crm_accounts.csv`) is een klantrelatie in het CRM. Een zakelijk account kan meerdere klantnummers hebben (vestigingen). Niet elke klant heeft een account, en een prospect heeft nog geen klantnummer.

## Soorten producten

| Soort | `products.category` | Kan een storing, geluid of lekkage hebben? |
|---|---|---|
| Apparaat | cv-ketel, warmtepomp, pomp, radiator, regeling, vloerverwarming | Ja |
| Onderdeel | onderdeel | Nee, alleen het apparaat waarin het zit |
| Dienst | dienst (installatie, onderhoudsbeurt) | Nee |

Een ticket als "De Onderhoudsbeurt maakt een tikkend geluid" past dus niet in dit model. Meld zulke tickets als afwijking in plaats van ze te beantwoorden.

## Afspraken

- **Omzet** = som van `quantity × unit_price` over orderregels, plus `shipping_cost` één keer per order. Orders met status `geannuleerd` tellen niet mee.
- **Verzendkosten** horen bij de order, niet bij elke orderregel.
- **Categorieën** van tickets staan in `exercises/ex04_opdrachtkaart/categories.yaml`. Een ticket heeft precies één categorie.
- **Klant en account** koppel je alleen via de klantnummers in de CRM-export. Koppel nooit op naam: verschillende klanten hebben dezelfde naam.
- **Segment** heet in de database `zakelijk` of `particulier`, in het CRM `B2B` of `B2C`.

## Orderstatus

| Status | Betekenis |
|---|---|
| `onderweg` | Verzonden, nog niet bevestigd als geleverd |
| `geleverd` | Bezorging bevestigd |
| `geannuleerd` | Geannuleerd vóór levering; telt niet mee in omzet |
| `retour` | Geleverd en teruggestuurd |

## Open vragen (de klant beslist)

- Telt een order met status `retour` mee in de omzet?
- Wanneer is een ticket urgent?
- Wat is een **actieve klant**: een account met status `Actief` in het CRM, of een klant met een order in de laatste twaalf maanden? Die twee geven verschillende aantallen.
- Een order staat al maanden op `onderweg`. Is dat nog onderweg, of is de status niet bijgewerkt?
- Een klant zegt niets ontvangen te hebben, maar de order staat op `geleverd`. Welke bron geldt?

## Aangevuld door ons duo

- 
- 
