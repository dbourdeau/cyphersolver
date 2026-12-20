"""merge_0068.py: merge the two blind readings of 0068R (t0068/A, t0068/B) by the rule of scripts/rebuild_jan1717.py merge_page
(agree -> value; one reader doubtful and the other's sure value among the options -> that value; else the union stays
doubtful); runs split at A's clear words. B's '|' marks are dropped. Writes t0068/0068R_merged.tsv and lists the doubts."""
import difflib, re
from pathlib import Path
H = Path(__file__).resolve().parent.parent / 't0068'
def items(path):
    out = []
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('#'): continue
        for m in re.finditer(r'<[^>]*>|\{[^}]*\}|\S+', line.split('||')[0]):
            t = m.group(0)
            if t.startswith('<'): out.append(('clear', t[1:-1]))
            elif t != '|' and not t.startswith('('): out.append(('tok', t))
    return out
def opts(t): return set(t[1:-1].split('|')) if t.startswith('{') else {t}
A = items(H / 'A' / '0068R.txt'); B = items(H / 'B' / '0068R.txt')
a = [x[1] for x in A if x[0] == 'tok']; b = [x[1] for x in B if x[0] == 'tok']; out = list(a)
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
    if op == 'equal': continue
    if op == 'insert': print('B has extra groups', b[j1:j2], 'after A index', i1 - 1); continue
    for k in range(i1, i2):
        m = j1 + (k - i1); bb = b[m] if (op == 'replace' and m < j2) else None; x = a[k]
        if bb is None: out[k] = '{%s|?}' % x.strip('{}'); continue
        if x.startswith('{') and not bb.startswith('{') and bb in opts(x): out[k] = bb; continue
        if bb.startswith('{') and not x.startswith('{') and x in opts(bb): out[k] = x; continue
        u = opts(x) | opts(bb); out[k] = '{' + '|'.join(sorted(u)) + '}' if len(u) > 1 else x
runs, cur, anchor, ti = [], [], '', 0
for x in A:
    if x[0] == 'clear':
        if cur: runs.append((anchor, cur)); cur = []
        anchor = (anchor + ' ' + x[1]).strip() if not cur and runs and anchor and False else x[1]
    else: cur.append(out[ti]); ti += 1
if cur: runs.append((anchor, cur))
with open(H / '0068R_merged.tsv', 'w', encoding='utf-8') as f:
    f.write('run_no\tpage\tanchor_words\tnumbers\tnotes\n')
    for i, (an, t) in enumerate(runs, 1): f.write(f'{i}\t0068R\t{an}\t{" ".join(t)}\t\n')
n = sum('{' in t for t in out); print('groups', len(out), 'B groups', len(b), 'doubtful after merge', n, 'runs', len(runs))
