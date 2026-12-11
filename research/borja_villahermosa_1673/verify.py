"""Check literal transfers with the locked 1678 key. Python 3.8+, standard library."""
import csv
import hashlib
from pathlib import Path

folder = Path(__file__).resolve().parent

def rows(path):
    with path.open(encoding='utf-8') as tab:
        return list(csv.DictReader(tab, delimiter='\t'))

key_path = folder / 'expanded_1678_key.tsv'
assert hashlib.sha256(key_path.read_bytes()).hexdigest() == 'b3e1e5d603bddec0747188ce07206c3a52a11e13a41048bb2d20baf55098daaf'
assert hashlib.sha256((folder / 'frozen_values.txt').read_bytes()).hexdigest() == 'fa5c7cb0a9d631d9159ebe64f40db1fda8f647d0da7e0645038c7acbe6d7d55c'
key = {entry['group']: entry['value'] for entry in rows(key_path)}
assert len(key) == 30
for entry in rows(folder / 'test_spans.tsv'):
    result = '|'.join(key.get(unit, f'[{unit}]') for unit in entry['groups'].split())
    assert result == entry['literal'], entry['location']
    print('f.' + entry['folio'], entry['groups'], result)
