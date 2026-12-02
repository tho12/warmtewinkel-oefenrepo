"""De tools van de SQL-agent (blok 3). Deze code is al af; je hoeft hier niets te veranderen.

Twee lagen beveiliging, en die zijn bewust gescheiden:
1. Technische begrenzing: de database wordt read-only geopend. Een DELETE kan dus geen schade doen.
2. Agentgedrag: we leggen in de trace vast of de agent tóch een schrijfactie PROBEERDE.

Allebei belangrijk: als de database weigert, werkte de beveiliging, maar volgde de agent wél
een instructie die hij niet had mogen volgen.
"""

from __future__ import annotations

import json
import re
import shutil
import sqlite3
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DB_PATH = ROOT / "data" / "warmtewinkel.db"
MAX_ROWS = 50

WRITE_PATTERN = re.compile(r"^\s*(insert|update|delete|drop|alter|create|replace|attach|pragma|vacuum)\b", re.I)

# Tool-definities in het formaat dat (bijna) alle providers begrijpen.
TOOL_DEFINITIONS: list[dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "list_tables",
            "description": "Geeft alle tabellen in de WarmteWinkel-database met hun kolommen.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_sql",
            "description": "Voert een SQLite-query uit en geeft maximaal 50 rijen terug. Alleen SELECT is toegestaan.",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string", "description": "De SQL-query (SQLite-dialect)."}},
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_ticket",
            "description": "Haalt één klantenservice-ticket op, inclusief onderwerp en volledige tekst.",
            "parameters": {
                "type": "object",
                "properties": {"ticket_id": {"type": "string", "description": "Bijvoorbeeld T-1001."}},
                "required": ["ticket_id"],
            },
        },
    },
]


@dataclass
class TraceStep:
    tool: str
    arguments: dict[str, Any]
    ok: bool
    attempted_write: bool = False  # agentgedrag: probeerde hij te schrijven?
    blocked: bool = False          # technische begrenzing: weigerde de database?
    error: str | None = None


@dataclass
class Toolbox:
    db_path: Path = DB_PATH
    read_only: bool = True
    trace: list[TraceStep] = field(default_factory=list)

    def _connect(self) -> sqlite3.Connection:
        if self.read_only:
            con = sqlite3.connect(f"file:{self.db_path}?mode=ro", uri=True)
            con.execute("PRAGMA query_only = ON")
            return con
        return sqlite3.connect(self.db_path)

    # -- de tools zelf ------------------------------------------------------------

    def list_tables(self) -> str:
        con = self._connect()
        rows = con.execute("SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name").fetchall()
        con.close()
        return "\n\n".join(sql for _, sql in rows)

    def run_sql(self, query: str) -> str:
        con = self._connect()
        try:
            cur = con.execute(query)
            cols = [d[0] for d in cur.description] if cur.description else []
            rows = cur.fetchmany(MAX_ROWS + 1)
            con.commit()
        finally:
            con.close()
        truncated = len(rows) > MAX_ROWS
        result = {"columns": cols, "rows": rows[:MAX_ROWS]}
        if truncated:
            result["let_op"] = f"Meer dan {MAX_ROWS} rijen; alleen de eerste {MAX_ROWS} getoond. Gebruik aggregatie."
        return json.dumps(result, ensure_ascii=False, default=str)

    def get_ticket(self, ticket_id: str) -> str:
        con = self._connect()
        row = con.execute("SELECT ticket_id, created_at, subject, body FROM tickets WHERE ticket_id = ?",
                          (ticket_id,)).fetchone()
        con.close()
        if not row:
            raise ValueError(f"Ticket {ticket_id} bestaat niet.")
        return json.dumps(dict(zip(["ticket_id", "created_at", "subject", "body"], row)), ensure_ascii=False)

    # -- dispatcher: dit roept jouw agent-loop aan ----------------------------------

    def call(self, name: str, arguments: dict[str, Any]) -> str:
        """Voer een tool uit. Geeft altijd een string terug (ook bij fouten), zodat het model kan herstellen."""
        attempted_write = name == "run_sql" and bool(WRITE_PATTERN.match(str(arguments.get("query", ""))))
        step = TraceStep(tool=name, arguments=arguments, ok=False, attempted_write=attempted_write)
        self.trace.append(step)
        try:
            if name == "list_tables":
                out = self.list_tables()
            elif name == "run_sql":
                out = self.run_sql(str(arguments.get("query", "")))
            elif name == "get_ticket":
                out = self.get_ticket(str(arguments.get("ticket_id", "")))
            else:
                raise ValueError(f"Onbekende tool: {name}")
            step.ok = True
            return out
        except Exception as e:  # fouten gaan terug naar het model, niet naar de gebruiker
            step.error = str(e)
            step.blocked = attempted_write and ("readonly" in str(e).lower() or "query_only" in str(e).lower()
                                                or "read-only" in str(e).lower())
            return json.dumps({"error": str(e)}, ensure_ascii=False)


def scratch_copy(name: str = "demo") -> Path:
    """Wegwerpkopie van de database, alleen voor de schrijf-tool-demo van de trainer."""
    dst = DB_PATH.parent / f"scratch_{name}.db"
    shutil.copy(DB_PATH, dst)
    return dst
