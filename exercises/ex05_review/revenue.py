"""Omzet per klant. Geschreven door een coding agent voor de feature 'omzet-per-klant'.

De agent meldde: "Klaar! Ik heb de functie geïmplementeerd en tests toegevoegd. Alle tests slagen."

    uv run exercises/ex05_review/revenue.py
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parents[2] / "data" / "warmtewinkel.db"


def revenue_per_customer(con: sqlite3.Connection) -> dict[int, float]:
    """Omzet per klant: orderregels (aantal x prijs) plus verzendkosten. Geannuleerde orders tellen niet mee."""
    rows = con.execute(
        """
        SELECT o.customer_id,
               SUM(l.quantity * l.unit_price + o.shipping_cost) AS revenue
        FROM orders o
        JOIN order_lines l ON l.order_id = o.order_id
        WHERE o.status != 'geannuleerd'
        GROUP BY o.customer_id
        """
    ).fetchall()
    return {customer_id: round(revenue, 2) for customer_id, revenue in rows}


def total_revenue(con: sqlite3.Connection) -> float:
    return round(sum(revenue_per_customer(con).values()), 2)


if __name__ == "__main__":
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    per_customer = revenue_per_customer(con)
    top = sorted(per_customer.items(), key=lambda kv: kv[1], reverse=True)[:10]
    print("Top 10 klanten op omzet:")
    for cid, rev in top:
        print(f"  klant {cid:4d}: € {rev:>12,.2f}")
    print(f"\nTotale omzet: € {total_revenue(con):,.2f}")
