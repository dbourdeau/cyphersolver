"""Counts from groups.tsv.

python3 count.py            totals and the figures quoted in NOTES.md
python3 count.py --per      one line per telegram as well

A group is a code group of the telegram (struck groups and the closing + are not counted).
  key    letters, names or grammar given by the key sheet (key.tsv)
  ours   our repair of one group (T227, group 27; never counted as read)
  open   a dictionary group, whose ink page was not photographed, or a group with a figure lost
"""
import collections, csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(open(os.path.join(HERE, 'groups.tsv'), encoding='utf-8'), delimiter='\t')
        if r['class'] not in ('clear', 'struck')]


def kind(r):
    if r['class'] == 'ours':
        return 'repaired by us'
    if r['class'] == 'open':
        return 'dictionary group, not read' if re.fullmatch(r'\d{5}', r['group']) else 'figure lost, not read'
    return 'letters' if 'letter table' in r['note'] else 'grammar' if 'grammar' in r['note'] else 'names'


n = len(rows)
K = collections.Counter(map(kind, rows))
read = K['letters'] + K['names'] + K['grammar']
after = sum('after our repair' in r['note'] for r in rows)
print(f'{len({r["tel"] for r in rows})} telegrams, {n} code groups')
for k in ('letters', 'names', 'grammar', 'repaired by us', 'dictionary group, not read', 'figure lost, not read'):
    print(f'  {k:28s} {K[k]:4d}')
print(f'decoded by the key sheet: {read} of {n} = {read / n:.1%}; '
      f'without the {after} groups that follow our repair in T227: {read - after} = {(read - after) / n:.1%}')
D = [r['group'] for r in rows if kind(r) == 'dictionary group, not read']
pages = collections.defaultdict(list)
for g in D:
    pages[g[:3]].append(g[3:])
print(f'dictionary groups: {len(D)} on {len(pages)} ink pages ({min(pages)}-{max(pages)}); '
      f'{sum(len(v) == 1 for v in pages.values())} pages occur once, {sum(len(set(v)) > 1 for v in pages.values())} carry two or more '
      f'different entries; entry number 44 or less in {sum(int(g[3:]) <= 44 for g in D)}')
one = [r['group'] for r in rows if re.fullmatch(r'1\d{4}', r['group'])]
print(f'groups that begin with 1: {len(one)}; of the form 1, NN + 9, NN (the name list of ../lizaso1937): '
      f'{sum(int(g[1:3]) == int(g[3:]) + 9 for g in one)}')
if '--per' in sys.argv:
    T = collections.OrderedDict()
    for r in rows:
        T.setdefault(r['tel'], collections.Counter())[r['class']] += 1
    for t, c in T.items():
        m = sum(c.values())
        print(f'{t}  {m:4d} groups  decoded {c["key"]:3d} = {c["key"] / m:5.1%}  ours {c["ours"]}  open {c["open"]:3d}')
