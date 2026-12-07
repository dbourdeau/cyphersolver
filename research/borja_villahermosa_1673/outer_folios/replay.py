"""Apply the prior Borja table and two independently documented tiers of additions."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import re

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('mode', choices=['frozen', 'office', 'context'], nargs='?', default='frozen')
mode = parser.parse_args().mode

def rows(name):
    with (base / name).open(encoding='utf-8', newline='') as file:
        return list(csv.DictReader(file, delimiter='\t'))

assert sha256((base / 'fixed-key.tsv').read_bytes()).hexdigest() == '4aaa5125af06378dab9dd8a8b572b9f15e03987a5f9010317809f1bac409ee01'
key = {r['group']: r['value'] for r in rows('fixed-key.tsv')}
assert len(key) == 77
for row in rows('additional.tsv'):
    if mode == 'context' or mode == 'office' and row['basis'] == 'office':
        assert row['group'] not in key
        key[row['group']] = row['value']

# Ignore the published spans, including the following 4 named in the PR 1383 locator.
# Indices below count from zero and include clear words and special signs.
old = {'f1v': {'2': set(range(1, 6)), '3': {*range(5), *range(6, 16)}},
       'f3r': {'1': set(range(8, 14)), '2': {13, 14}}}
print(f'{mode}: {len(key)} values')
for folio in ['f1v', 'f3r']:
    total = assigned = prior = doubtful = modified = 0
    print(folio)
    for row in rows(folio + '.tsv'):
        units = re.findall(r'<[^>]*>|\{[^}]*\}|\S+', row['units'])
        literal = []
        for index, unit in enumerate(units):
            if unit.isdecimal():
                if index in old[folio].get(row['line'], set()):
                    prior += 1
                else:
                    total += 1
                    assigned += unit in key
                literal.append(key.get(unit, '[' + unit + ']'))
            else:
                doubtful += unit.startswith('{uncertain:')
                modified += unit.startswith('{barred:')
                literal.append(unit)
        print(row['line'], '|'.join(literal), sep='\t')
    assert prior == {'f1v': 20, 'f3r': 8}[folio]
    print(f'Previously unreported numeral positions assigned: {assigned}/{total}. Previously reported: {prior}. Doubtful groups excluded: {doubtful}. Marked numerals excluded: {modified}.')
