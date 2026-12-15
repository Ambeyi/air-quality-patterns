"""Draw the share of valid CO readings at each clock hour."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parent / 'results'
with (root/'hours.csv').open() as stream:
    rows = list(csv.DictReader(stream))
low = min(rows, key=lambda r: float(r['coverage']))
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 350">',
       '<title>Valid CO readings as a percentage of timestamps by hour</title>',
       '<rect width="800" height="350" fill="#f7fafb"/>',
       '<g font-family="sans-serif" fill="#17334a" font-size="14">',
       '<text x="32" y="34" font-size="21">Share of timestamps with a CO reading</text>']
for pct in (0, 25, 50, 75, 100):
    y = 280 - 2*pct
    svg.append(f'<path d="M65 {y} H782" stroke="#d3dfe5"/>')
    svg.append(f'<text x="56" y="{y+5}" text-anchor="end">{pct}%</text>')
for row in rows:
    hour, fraction = int(row['hour']), float(row['coverage'])
    x, height = 70 + 30*hour, 200*fraction
    colour = '#bc4a1c' if row is low else '#137570'
    svg.append(f'<rect x="{x}" y="{280-height}" width="21" height="{height}" fill="{colour}"/>')
    svg.append(f'<text x="{x+10}" y="301" text-anchor="middle">{hour:02d}</text>')
    if row is low:
        svg.append(f'<text x="32" y="59" fill="{colour}">Lowest coverage: {hour:02d}:00 · {fraction:.1%}</text>')
svg.append('<text x="420" y="331" text-anchor="middle">Hour of day</text></g></svg>')
(root/'coverage.svg').write_text(chr(10).join(svg), encoding='utf-8')
