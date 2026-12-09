"""Summarize archived comparison CSVs; does not rerun simulations."""
import csv
from pathlib import Path
root = Path(__file__).resolve().parent

def read(path):
    with (root / path).open(newline='') as f:
        return list(csv.DictReader(f))

for path in ('network_replication_comparison.csv',
             'replication/independent_supplementary/comparison.csv'):
    rows = read(path)
    z = [abs(float(v)) for row in rows for k, v in row.items()
         if (k == 'z' or k.endswith('_z')) and v]
    print(f'{path}: {len(rows)} rows, {len(z)} defined z values, max |z|={max(z):.12g}')
    assert max(z) < 3
rows = read('replication/independent_supplementary/replication.csv')
print(f'Supplementary: {len(rows)} configurations, {sum(int(r["n"]) for r in rows)} histories; max identity error={max(float(r["max_identity_error"]) for r in rows):.12g}')
