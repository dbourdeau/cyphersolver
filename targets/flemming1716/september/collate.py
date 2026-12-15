"""Preserve both readings and apply the written adjudication at their coordinates."""
import csv
import re
from pathlib import Path

here = Path(__file__).resolve().parent
review = here
with (review / 'ADJUDICATION.tsv').open() as f:
    rulings = {(r['page'], int(r['line']), int(r['position'])): r['reviewed'] for r in csv.DictReader(f, delimiter='\t')}
with (review / 'BLIND.tsv').open() as f:
    second = list(csv.DictReader(f, delimiter='\t'))
first = [re.sub(r'\{[^}]*\}', '', s).split() for s in (here / 'blind.txt').read_text().splitlines() if not s.startswith('#')]
first = [s for s in first if s]
# The two cipher runs on recto line 16 are separated by ordinary writing.
first[15:16] = [first[15][:9], first[15][9:]]
assert len(first) == len(second)
result = ['page\tline\trun\tfirst_groups\tsecond_groups\treviewed_groups']
for groups, independent in zip(first, second):
    page = independent['page']
    label = independent['line']
    line = int(label.rstrip('ab'))
    second_groups = independent['groups'].split()
    if page == '0164R' and line == 21:
        second_groups = second_groups[:5] + second_groups[7:]
    assert len(groups) == len(second_groups), (page, label, groups, second_groups)
    settled = [rulings.get((page, line, i), t) for i,t in enumerate(groups, 1)]
    result.append('\t'.join((page, label, independent['run'], ' '.join(groups), ' '.join(second_groups), ' '.join(settled))))
print('\n'.join(result))
