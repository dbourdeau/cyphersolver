"""Replay readings.tsv against the frozen Flemming alphabet and compare the copies."""
import csv
import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
KEY_HASH = '4efc0bd898b4ed8ee0056868ef149b61e4832011d4f498382fa2e9ead805a1e6'
key_path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'key' / 'key_v1.tsv'
if hashlib.sha256(key_path.read_bytes()).hexdigest() != KEY_HASH:
    raise SystemExit('Expected the original Feldman/project table from the Flemming target.')
with key_path.open(encoding='utf-8') as table:
    values = {row['number']: row['value'] for row in csv.DictReader(table, delimiter='\t')}

copies = {}
with (HERE / 'readings.tsv').open(encoding='utf-8') as source:
    for row in csv.DictReader(source, delimiter='\t'):
        groups = row['groups'].split()
        actual = ''.join(values.get(group, f'[{group}]') for group in groups)
        if actual != row['strict']:
            raise SystemExit(f"{row['frame']} {row['citation']}: {actual!r} != {row['strict']!r}")
        copies.setdefault(row['witness'], []).extend(groups)
        print(f"{row['witness']} {row['frame']} | {row['citation']} | {actual}")
if copies['17-A'] != copies['17-B'][:len(copies['17-A'])]:
    raise SystemExit('The 2 June name and assignment disagree across copies.')
if copies['21-A'] != copies['21-B']:
    raise SystemExit('The 13 June groups disagree across copies.')
print(f"13 June: {len(copies['21-A'])} numeric groups per copy, including name codes and nulls.")
