"""Aansluitcijfers voor WarmteWinkel: tellingen en omzet, alleen-lezen.

Draai:  uv run exercises/skills/warmtewinkel-data/scripts/aansluiting.py
"""
import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parents[4] / "data" / "warmtewinkel.db"

OMZET = """
WITH regels AS (SELECT order_id, SUM(quantity * unit_price) AS bedrag FROM order_lines GROUP BY order_id)
SELECT ROUND(SUM(regels.bedrag + o.shipping_cost), 2)
FROM orders o JOIN regels USING (order_id)
WHERE o.status NOT IN ({})
"""


def main() -> None:
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    for tabel in ("customers", "orders", "order_lines", "tickets", "products"):
        print(f"{tabel:12s} {con.execute(f'SELECT COUNT(*) FROM {tabel}').fetchone()[0]:>6}")
    print("\nOrders per status:")
    for status, n in con.execute("SELECT status, COUNT(*) FROM orders GROUP BY status ORDER BY status"):
        print(f"  {status:12s} {n:>4}")
    zonder_geannuleerd = con.execute(OMZET.format("'geannuleerd'")).fetchone()[0]
    zonder_retour = con.execute(OMZET.format("'geannuleerd', 'retour'")).fetchone()[0]
    print(f"\nOmzet zonder geannuleerd, met retour:       € {zonder_geannuleerd:>14,.2f}")
    print(f"Omzet zonder geannuleerd en zonder retour:  € {zonder_retour:>14,.2f}")
    print("Telt retour mee? Dat is een afspraak met de klant; zie BEGRIPPEN.md.")


if __name__ == "__main__":
    main()
