"""Grade new code W values from alignment.tsv (align_w2.py output).
An occurrence is ANCHORED when the groups on both sides are 1757 groups whose aligned gloss equals their 1757 value.
Value per group: the value of its anchored occurrences if they all agree.
Grades: 'several witnesses' (>=2 anchored occurrences agree), 'single witness' (exactly 1 anchored occurrence, no
anchored disagreement), 'unsettled' (no anchored occurrence, or anchored occurrences disagree).
Usage: python3 -I grade_w2.py KEY1757.tsv ALIGNMENT.tsv OUT.tsv"""
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from align_w2 import load_key
key = load_key(sys.argv[1])
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf-8')][1:]
def ok(i):
    if i < 0 or i >= len(rows): return False
    r = rows[i]
    return r[2] == '1757' and r[3] == key.get(r[1])
occ = collections.defaultdict(list)
for i, r in enumerate(rows):
    if r[2] == 'new':
        occ[r[1]].append((r[0], r[3], ok(i-1) and ok(i+1), r[4], r[5]))
out = open(sys.argv[3], 'w', encoding='utf-8', newline='')
out.write('group\tvalue_v2\tgrade\tanchored_agreeing\toccurrences\tall_aligned_values\tevidence (position: left|value|right; * = anchored)\n')
cnt = collections.Counter()
for g in sorted(occ, key=int):
    o = occ[g]
    anch = [v for _, v, a, _, _ in o if a and v]
    vals = collections.Counter(anch)
    if len(vals) == 1:
        v, n = vals.most_common(1)[0]
        grade = 'several witnesses' if n >= 2 else 'single witness'
    else:
        v, n, grade = '', 0, 'unsettled'
    if v:
        d = sum(1 for _, x, _, _, _ in o if x != v)
        if d:
            grade += f'; {d} of {len(o)} occurrences align differently'
    cnt[grade.split(';')[0]] += 1
    allv = collections.Counter(x for _, x, _, _, _ in o)
    ev = ' ; '.join(f"{p}: {l}|{x}|{r}{'*' if a else ''}" for p, x, a, l, r in o)
    out.write(f"{g}\t{v}\t{grade}\t{n}\t{len(o)}\t{'; '.join(f'{k or chr(8709)} ({c})' for k, c in allv.most_common())}\t{ev}\n")
print(dict(cnt))
