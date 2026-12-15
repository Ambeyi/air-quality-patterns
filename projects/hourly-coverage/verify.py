"""Cross-check all weights and means using decimal arithmetic."""
import csv
import sys
from decimal import Decimal as D
from pathlib import Path


def read(path):
    with open(path, encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def check(value, expected):
    if abs(D(value) - expected) > D('1e-12'):
        raise ValueError((value, expected))


root = Path(__file__).resolve().parent / 'results'
source = sorted(read(sys.argv[1]), key=lambda r: int(r['hour']))
hours = read(root/'hours.csv')
means = read(root/'comparison.csv')
if len(hours) != 24 or len(source) != 24 or len(means) != 3:
    raise ValueError('Unexpected report dimensions')
expected = []
for key in ('valid_co', 'observations', None):
    weights = [D(r[key]) if key else D(1) for r in source]
    total = sum(weights)
    avg = sum(w * D(r['mean_co']) for w, r in zip(weights, source)) / total
    expected.append(avg)
    if key:
        field = 'observed_weight' if key == 'valid_co' else 'target_weight'
        for h, w in enumerate(weights):
            check(hours[h]['hour'], D(h))
            check(hours[h][field], w / total)
for row, avg in zip(means, expected):
    check(row['mean_co'], avg)
    check(row['change'], avg - expected[0])
check(sum(D(r['contribution']) for r in hours), expected[1] - expected[0])
print('Verified 48 weights, three means, changes and contribution total')
