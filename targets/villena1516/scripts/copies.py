"""copies.py [list] : how far do the two copies of the repeated passage agree?

The writer copied 2R.26 - 3L.29 a second time at 3R.40 - 4L.33 (up to the mark ‡). Both are in transcription.txt.
Each copy is turned into a row of signs: cover words by their entry in key.json (so bota / vota is one cover), words in clear and runs of
graphic signs as they stand; struck words, blots, dots and the null 9 are left out. The rows are aligned (longest common subsequence).
With "list" every difference is printed."""
import json, os, re, sys
from difflib import SequenceMatcher
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, '..')
K = json.load(open(os.path.join(UP, 'key.json'), encoding='utf-8'))['covers']
BY = {s: c for c, e in K.items() for s in [*e.get('spellings', []), c]}
PAGES = ['1', '2L', '2R', '3L', '3R', '4L', '4R']

def rows():
    """[page, line, sign] of the whole letter; words broken at a line end are joined"""
    out = []; carry = None
    for l in open(os.path.join(UP, 'transcription.txt'), encoding='utf-8'):
        m = re.match(r'(\d[LR]?)\.(\d+)  (.*)', l.rstrip('\n'))
        if not m: continue
        pg, ln = m.group(1), int(m.group(2))
        for t in re.findall(r'\{[^}]*\}|\S+', m.group(3)):
            if t == '.' or t.startswith(('{struck', '{blot')): continue
            if t == '‡': out.append([pg, ln, '‡']); continue
            if t.startswith('{lost'): out.append([pg, ln, '…']); continue
            if t.startswith('{'): out.append([pg, ln, t[1:-1].split(' ', 1)[1]]); continue
            if t.startswith('='): out.append([pg, carry[0], norm(carry[1] + t[1:])]); continue
            if t.endswith(('=', '=?')): carry = [ln, t.rstrip('=?')]; continue
            out.append([pg, ln, norm(t)])
    return [r for r in out if r[2] != '9']

def norm(t):
    if t.startswith('*'): return t.lower()
    u = t[:-1] if len(t) > 1 and t.endswith('?') else t
    return BY.get(u) or BY.get(re.sub(r'[\[\]]', '', u)) or u

R = rows(); at = lambda r: (PAGES.index(r[0]), r[1])
first = [r for r in R if (2, 26) <= at(r) <= (3, 29)]; second = [r for r in R if (4, 40) <= at(r) and at(r) <= (5, 33)]
second = second[:next(i for i, r in enumerate(second) if r[2] == '‡')]
a, b = [r[2] for r in first], [r[2] for r in second]
# the second copy begins inside 2R.26 and ends inside 3L.29
i0 = next(i for i in range(len(a)) if a[i:i + 3] == b[1:4]) - 1; a, first = a[i0:], first[i0:]
m = SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
if m[-1][0] == 'delete': a, first = a[:m[-1][1]], first[:m[-1][1]]; m = m[:-1]
same = sum(x[2] - x[1] for x in m if x[0] == 'equal')
print(f'first copy  {first[0][0]}.{first[0][1]} - {first[-1][0]}.{first[-1][1]}: {len(a)} signs;  second copy  {second[0][0]}.{second[0][1]} - {second[-1][0]}.{second[-1][1]}: {len(b)} signs')
print(f'{same} are the same in both, in the same order = {same / len(a):.1%} of the first and {same / len(b):.1%} of the second; {sum(x[0] != "equal" for x in m)} places differ')
if 'list' in sys.argv:
    for op, i, j, k, l in m:
        if op != 'equal': print(f'  {first[min(i, len(first) - 1)][0]}.{first[min(i, len(first) - 1)][1]:<3d}{" ".join(a[i:j]) or "-":45s} | {second[min(k, len(second) - 1)][0]}.{second[min(k, len(second) - 1)][1]:<3d}{" ".join(b[k:l]) or "-"}')
