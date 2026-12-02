"""Print één ticket uit de database, alleen-lezen.

Draai:  py exercises/ex02_context/toon_ticket.py T-1042
"""
import sqlite3
import sys
from pathlib import Path

DB = Path(__file__).resolve().parents[2] / "data" / "warmtewinkel.db"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Gebruik: py exercises/ex02_context/toon_ticket.py T-1042")
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    rij = con.execute("SELECT ticket_id, created_at, subject, body FROM tickets WHERE ticket_id = ?",
                      (sys.argv[1],)).fetchone()
    if rij is None:
        sys.exit(f"Ticket {sys.argv[1]} niet gevonden.")
    print(f"{rij[0]} · {rij[1]} · {rij[2]}\n\n{rij[3]}")


if __name__ == "__main__":
    main()
