"""Blok 5, stap 4: bootst een tweede agent-wijziging na die stilletjes gedrag verandert.

Deelnemers draaien dit NA hun herstel:
    uv run exercises/ex05_review/simulate_bad_change.py

Het script verandert het statusfilter in revenue.py en commit dat als 'refactor'.
Opdracht: vind wat er veranderd is (git log, git show) en draai het terug (git revert HEAD).
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

PATH = Path(__file__).resolve().parent / "revenue.py"

src = PATH.read_text(encoding="utf-8")
new, n = re.subn(r"status\s*!=\s*'geannuleerd'", "status = 'geleverd'", src)
if n == 0:
    raise SystemExit("Statusfilter niet gevonden; is revenue.py al aangepast? Vraag de trainer.")
new = new.replace("Geannuleerde orders tellen niet mee.", "Opgeschoond voor leesbaarheid.")
PATH.write_text(new, encoding="utf-8")

subprocess.run(["git", "add", str(PATH)], check=True)
subprocess.run(["git", "commit", "-m", "refactor: leesbaarheid revenue.py (agent)"], check=True)
print("\nDe agent heeft een 'refactor' gecommit. Klopt de omzet nog? Bekijk: git show HEAD")
