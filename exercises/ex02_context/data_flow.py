"""Toon lokaal een mogelijke payload; dit script verstuurt niets.

Let op: laat je Copilot dit commando draaien, dan kan de terminaluitvoer wél
in zijn cloudcontext terechtkomen. Gebruik alleen deze synthetische CSV.
"""
import argparse
import csv
import json
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

CSV = Path(__file__).with_name('klanten_synthetisch.csv')


def payload(mode: str, path: Path = CSV):
    with path.open(newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        columns = reader.fieldnames
    if mode == 'schema':
        return {'columns': columns, 'definition': 'omzet = som bedrag, exclusief geannuleerd'}
    if mode == 'rows':
        return rows
    if mode != 'aggregate':
        raise ValueError('Kies schema, rows of aggregate')
    totals = defaultdict(Decimal)
    for row in rows:
        if row['status'] != 'geannuleerd':
            totals[row['maand']] += Decimal(row['bedrag'])
    return [{'maand': month, 'omzet': str(total)} for month, total in sorted(totals.items())]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['schema', 'rows', 'aggregate'], default='aggregate')
    args = parser.parse_args()
    print('LOKALE VOORVERTONING — dit script heeft geen netwerkcode. Copilot kan uitvoer meesturen.')
    print(json.dumps(payload(args.mode), ensure_ascii=False, indent=2))
