#!/usr/bin/env python3
"""Second count for the letters of 1748, kept apart from count.py.

count.py counts a word of 1748 as read only when key.tsv (values of 1747, unchanged) gives every sign of it. Here a word
in [ ] is also counted when every number missing in it has a value in new_values_1748.tsv that comes from ANOTHER letter
of 1748 than the one being counted. A value from the letter's own office decipherment is never used.
    python3 count_second.py
"""
import collections, csv, pathlib, re
import count
H = pathlib.Path(__file__).resolve().parent
# Places where the value from another letter goes against the office's sheet and is not counted: letter, number, which occurrence.
# 2 March ^465 (min on 23 April; here a captain is meant); undated ^543 (Prins on 10 February; the office has no word there);
# 23 April, last ^240 (eenige elsewhere; the office has die).
NOFIT = {('1748mar02', '^465', 1), ('1748undated', '^543', 1), ('1748apr23', '^240', 3)}
V = collections.defaultdict(list)
for r in csv.DictReader(open(H / 'new_values_1748.tsv', encoding='utf-8'), delimiter='\t'):
    V[r['code']].append((r['letter'], r['value']))
tot = [0, 0, 0]
for doc, _ in count.DOCS:
    if not doc.startswith('1748'):
        continue
    rows = count.count_doc(doc); first = sum(s == 'read' for _, s in rows); more = []
    nth = collections.Counter()
    for w, s in rows:
        c = re.findall(r'[\^_¯]?\d+', w)
        nth.update(c)
        if s == 'hole' and c and all((doc, x, nth[x]) not in NOFIT and any(l != doc for l, _ in V[x]) for x in c):
            more.append(w + ' = ' + ' + '.join(next(v for l, v in V[x] if l != doc) for x in c))
    n = len(rows); tot = [tot[0] + n, tot[1] + first, tot[2] + first + len(more)]
    print(f'{doc}: {n} words; 1747 key alone {first} ({first / n:.1%}); with other letters of 1748 {first + len(more)} ({(first + len(more)) / n:.1%})')
    for m in more:
        print('    ' + m)
print(f'all: {tot[0]} words; {tot[1]} ({tot[1] / tot[0]:.1%}); {tot[2]} ({tot[2] / tot[0]:.1%})')
