"""Print changes around the frozen-anchor optima and inspect placement sensitivity."""
from collections import Counter, defaultdict
import csv
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from placements import OUT, WIDTH, HEIGHT, load_fit, load_anchors, profile

baseline, to_plain, lo, hi, default, groups = load_fit()
expected, labels = load_anchors({to_plain[i] for i in range(default[0], hi)})
with (OUT / 'masked-all.tsv').open() as file:
    rows = list(csv.DictReader(file, delimiter='\t'))
opt = max(int(row['net']) for row in rows)
for i, group in enumerate(groups):
    column = f'g{i + 74}'
    p = profile(group, to_plain, lo, hi, expected)
    top = max(row[0] for row in p)
    print(f'{i+74} {group}: max individual {top}; starts {[j + lo + 1 for j, row in enumerate(p) if row[0] == top]}')
    print('  net >= optimum-2:', dict(sorted(Counter(int(row[column]) for row in rows if int(row['net']) >= opt-2).items())))
    opt_without = max(int(row['net']) for row in rows if int(row[column]) != (391, 413, 440)[i])
    print('  best triple when leading start excluded:', opt_without)

for label, starts in [('default', tuple(i + 1 for i in default)), ('best', (391,413,440)), ('near', (391,396,440)), ('near', (391,397,440)), ('contiguous', (391,396,401))]:
    print('\n', label, starts, sep=' ')
    flat = list(baseline)
    touched = defaultdict(list)
    for index, (group, pos) in enumerate(zip(groups, starts), 74):
        for j, char in enumerate(group):
            p = to_plain[pos + j - 1]
            assert flat[p] == '?'
            flat[p] = char
            val = expected.get(p)
            touched[p // WIDTH].append(f'{p%WIDTH+1}:{char}/{val or "-"}#{index}')
    for row, additions in sorted(touched.items()):
        p = row * WIDTH
        print(f'{row+1:2} {baseline[p:p+WIDTH]} {"".join(flat[p:p+WIDTH])} {" ".join(additions)}')
