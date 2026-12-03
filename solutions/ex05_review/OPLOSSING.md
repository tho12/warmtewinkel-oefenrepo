# Oplossing blok 5

## De fout

`shipping_cost` staat per **order**, maar de query telt hem op per **orderregel**:

```sql
SUM(l.quantity * l.unit_price + o.shipping_cost)   -- verzendkosten x aantal regels
```

Een order met 3 regels en € 24,95 verzendkosten telt dus € 74,85 aan verzendkosten.

## Waarom de tests hem niet zien

In de testdata heeft elke order precies **één** orderregel. Dan is "per regel" toevallig gelijk aan
"per order". De tests delen dezelfde verkeerde aanname als de code: ze zijn door dezelfde agent
geschreven, vanuit hetzelfde (verkeerde) beeld van de data.

## Correcte query

```sql
WITH lines AS (
    SELECT order_id, SUM(quantity * unit_price) AS line_total
    FROM order_lines GROUP BY order_id
)
SELECT o.customer_id, SUM(lines.line_total + o.shipping_cost) AS revenue
FROM orders o
JOIN lines ON lines.order_id = o.order_id
WHERE o.status != 'geannuleerd'
GROUP BY o.customer_id
```

## Onafhankelijke test (aansluitcontrole op de echte database)

```python
import sqlite3
from exercises.ex05_review.revenue import DB, total_revenue

def test_total_reconciles_with_source_tables():
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    lines = con.execute("""SELECT SUM(l.quantity * l.unit_price) FROM order_lines l
                           JOIN orders o USING (order_id) WHERE o.status != 'geannuleerd'""").fetchone()[0]
    shipping = con.execute("SELECT SUM(shipping_cost) FROM orders WHERE status != 'geannuleerd'").fetchone()[0]
    assert total_revenue(con) == round(lines + shipping, 2)
```

Met de foute versie: € 1.384.894,45 tegenover de juiste € 1.376.399,60. Een verschil van ruim
€ 8.000, ofwel 0,6%: klein genoeg om in een dashboard niet op te vallen.

Ook goed: een extra unit-test met een order van **meerdere** regels.

## De "verbetering" in stap 4

`exercises/ex05_review/simulate_bad_change.py` verandert het filter `status != 'geannuleerd'` in
`status = 'geleverd'`, met als commitboodschap "refactor: leesbaarheid". Nu tellen orders die
onderweg of retour zijn niet meer mee. Dat is een gedragswijziging verpakt als refactor.
Met de aansluitcontrole hierboven wordt die meteen rood.
