import csv
import math


def parse(stream):
    hours = {}
    for row in csv.DictReader(stream):
        h, n, valid = (int(row[k]) for k in ('hour', 'observations', 'valid_co'))
        mean = float(row['mean_co'])
        if h in hours or not 0 < valid <= n or not math.isfinite(mean):
            raise ValueError(f'Invalid or duplicate hour: {h}')
        hours[h] = (h, n, valid, mean)
    if set(hours) != set(range(24)):
        raise ValueError('Expected one row for each hour 0–23')
    return sorted(hours.values())
