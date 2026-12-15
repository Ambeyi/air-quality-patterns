import csv
import sqlite3
import sys
from math import fsum
from pathlib import Path
from hourly import parse

ROOT = Path(__file__).resolve().parent


def analyse(data):
    with sqlite3.connect(':memory:') as db:
        db.row_factory = sqlite3.Row
        db.execute('CREATE TABLE hourly(hour INTEGER, n INTEGER, valid INTEGER, mean_co REAL)')
        db.executemany('INSERT INTO hourly VALUES (?,?,?,?)', data)
        detail = [dict(r) for r in db.execute((ROOT/'weights.sql').read_text())]
    pooled = fsum(r['mean_co'] * r['observed_weight'] for r in detail)
    summary = []
    for label, key in [('valid readings', 'observed_weight'),
                       ('all timestamps', 'target_weight'), ('equal hours', None)]:
        mean = fsum(r['mean_co'] * (r[key] if key else 1/24) for r in detail)
        summary.append(dict(weighting=label, mean_co=mean, change=mean-pooled))
    return detail, summary


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig', newline='') as stream:
        reports = analyse(parse(stream))
    (ROOT/'results').mkdir(exist_ok=True)
    for name, rows in zip(['hours', 'comparison'], reports):
        with (ROOT/'results'/f'{name}.csv').open('w', newline='') as out:
            writer = csv.DictWriter(out, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
