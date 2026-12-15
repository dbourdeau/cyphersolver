"""Replay the same four 1673 lines at each stage of the office-supported key."""
import csv
import hashlib
from pathlib import Path
import re

here = Path(__file__).resolve().parent
root = here.parent
def rows(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter='\t'))

def run(label, key):
    print(label)
    covered = total = 0
    for row in rows(here/'lines.tsv'):
        units = re.findall(r'<[^>]+>|\{[^}]+\}|\S+', row['units'])
        print(row['line'], '·'.join(key.get(u, '[' + u + ']' if u.isdecimal() else u) for u in units))
        total += sum(u.isdecimal() for u in units)
        covered += sum(u in key for u in units)
    print(f'{covered}/{total} agreed numerals')
    return covered, total

original = root/'expanded_1678_key.tsv'
assert hashlib.sha256(original.read_bytes()).hexdigest() == 'b3e1e5d603bddec0747188ce07206c3a52a11e13a41048bb2d20baf55098daaf'
key = {r['group']: r['value'] for r in rows(original)}
assert run('30 original 1678 values', key) == (18, 35)
for stage, expected in [('62',29),('69',31)]:
    for row in rows(root/'f2r_1678_alignments.tsv'):
        if row['stage'] == stage:
            groups = row['groups'].split()
            values = row['units'].split()
            assert len(groups) == len(values)
            for group, value in zip(groups, values):
                assert key.get(group,value) == value
                key[group] = value
    assert len(key) == int(stage)
    assert run(stage + ' 1678 values', key) == (expected, 35)
april = {r['group']: r['value'] for r in rows(root/'f2v/frozen.tsv')}
assert len(april) == 71 and all(april.get(g) == v for g, v in key.items())
key = april
for filename in ['april_anchors.tsv','later_anchors.tsv']:
    for row in rows(root/'f2v'/filename):
        key[row['group']] = row['value']
assert len(key) == 77
assert run('77 previously grounded 1678–79 values',key) == (32,35)
assert '82' not in key and '48' not in key
assert run('Add earlier 1673-only hypothesis 82=pi', {**key,'82':'pi'}) == (33,35)
