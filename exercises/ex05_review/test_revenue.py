"""Tests voor revenue.py, ook geschreven door de agent. Ze zijn groen.

    uv run pytest exercises/ex05_review -q
"""

from __future__ import annotations

import sqlite3

import pytest

from exercises.ex05_review.revenue import revenue_per_customer, total_revenue


@pytest.fixture
def con():
    con = sqlite3.connect(":memory:")
    con.executescript(
        """
        CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, order_date TEXT, status TEXT, shipping_cost REAL);
        CREATE TABLE order_lines (order_line_id INTEGER, order_id INTEGER, product_id INTEGER,
                                  quantity INTEGER, unit_price REAL);
        INSERT INTO orders VALUES (1, 10, '2025-01-05', 'geleverd',    9.95);
        INSERT INTO orders VALUES (2, 10, '2025-02-11', 'geleverd',    0.00);
        INSERT INTO orders VALUES (3, 20, '2025-03-02', 'geleverd',   24.95);
        INSERT INTO orders VALUES (4, 20, '2025-03-09', 'geannuleerd', 9.95);
        INSERT INTO order_lines VALUES (1, 1, 106, 2, 129.00);
        INSERT INTO order_lines VALUES (2, 2, 108, 1, 219.00);
        INSERT INTO order_lines VALUES (3, 3, 101, 1, 1450.00);
        INSERT INTO order_lines VALUES (4, 4, 105, 1, 189.00);
        """
    )
    return con


def test_revenue_includes_shipping(con):
    assert revenue_per_customer(con)[10] == pytest.approx(2 * 129.00 + 9.95 + 219.00)


def test_cancelled_orders_excluded(con):
    assert revenue_per_customer(con)[20] == pytest.approx(1450.00 + 24.95)


def test_total(con):
    assert total_revenue(con) == pytest.approx(258.00 + 9.95 + 219.00 + 1450.00 + 24.95)
