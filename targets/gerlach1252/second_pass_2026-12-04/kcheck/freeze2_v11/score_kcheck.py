# score_kcheck.py v1.0 4Dec2026: scores the blind o-with-hook = k recheck exactly as PREREG_KCHECK v1.0 section 5.
# usage: python3 -I score_kcheck.py <IDMAP.tsv> <J1/ANSWERS.tsv> <J2/ANSWERS.tsv> <J3/ANSWERS.tsv> <out.md>
import sys, csv, math
from collections import Counter, defaultdict
idmap, a1, a2, a3, out = sys.argv[1:6]
LET = set('kgolhd')
M = {r['id']: r for r in csv.DictReader(open(idmap), delimiter='\t')}

def load(p):
    ans = {}
    lines = [l.rstrip('\n') for l in open(p, encoding='utf-8') if l.strip()]
    for l in lines[1:]:
        f = [x.strip() for x in l.split('\t')]
        if len(f) < 2: continue
        i = f[0]; L = f[1].lower()
        ans[i] = (L if L in LET else '-', f[2] if len(f) > 2 else '', f[3] if len(f) > 3 else '')
    return ans

J = [load(p) for p in (a1, a2, a3)]
rows = []
for i, m in M.items():
    v = [j.get(i, ('-', '', ''))[0] for j in J]     # blank or other letter scores as '-' (neither k nor g)
    c = Counter(x for x in v if x in LET)
    top = [L for L, n in c.items() if n >= 2]
    verdict = top[0] if top else 'split'
    rows.append((i, m, v, verdict))

easy = [r for r in rows if r[1]['role'] == 'control' and r[1]['true_letter'] != 'g']
gctl = [r for r in rows if r[1]['role'] == 'control' and r[1]['true_letter'] == 'g']
disp = [r for r in rows if r[1]['role'] == 'disputed']
easy_ok = sum(r[3] == r[1]['true_letter'] for r in easy)
K = sum(r[3] == 'k' for r in disp)
Gc = sum(r[3] == 'g' for r in gctl)
assert len(easy) == 30 and len(gctl) == 12 and len(disp) == 21, (len(easy), len(gctl), len(disp))
if easy_ok < 25: outcome = 'INVALID'
elif K <= 10 or Gc <= 6: outcome = 'REJECTED'
elif K >= 17 and Gc >= 10: outcome = 'CONFIRMED'
else: outcome = 'MIXED'

words = defaultdict(list)
for r in disp:
    wk = r[1]['word_key']
    if wk != 'hole': words[wk].append(r)
def qualifies(r):
    if outcome == 'CONFIRMED': return r[3] == 'k'
    if outcome == 'MIXED': return r[2] == ['k', 'k', 'k']
    return False
credited = sorted(w for w, rs in words.items() if all(qualifies(r) for r in rs))
fig = 783 + len(credited)
BASE = {'171': (99, 92, 95), '172': (82, 79, 78), '173': (101, 97, 96), '174': (91, 89, 87), '174a': (88, 83, 84),
        '175': (84, 76, 80), '175b': (87, 81, 83), '176': (97, 89, 93), '177': (68, 64, 65), '178': (35, 33, 34)}
perpage = Counter(w.split()[1] for w in credited)

o = []
o.append('# KCHECK result (scored by score_kcheck.py v1.0, PREREG_KCHECK v1.0 section 5)\n')
o.append(f'- Easy controls correct by majority: {easy_ok} / 30 (gate >= 25): {"met" if easy_ok >= 25 else "NOT met"}')
o.append(f'- K = disputed judged k by majority: {K} / 21')
o.append(f'- Gc = g controls judged g by majority: {Gc} / 12')
o.append(f'- Outcome: **{outcome}**')
o.append(f'- Words credited: {len(credited)} ({", ".join(credited) if credited else "none"})')
o.append(f'- Batch figure: 783 + {len(credited)} = {fig} / 832 = {100 * fig / 832:.2f}% (bar 791): {"passes" if fig >= 791 else "fails"} by {abs(fig - 791)}')
o.append('\n## Per page\n\n| page | words | read | need | passes |\n|---|---|---|---|---|')
tot = 0
for p, (w, base, need) in BASE.items():
    rd = base + perpage.get(p, 0); tot += rd
    o.append(f'| {p} | {w} | {base} + {perpage.get(p, 0)} = {rd} | {need} | {"yes" if rd >= need else "no"} |')
o.append(f'\nSum of pages: {tot} (must equal {fig}).')
o.append('\n## Disputed items\n\n| id | page line | word | J1 | J2 | J3 | verdict |\n|---|---|---|---|---|---|---|')
for r in sorted(disp, key=lambda r: (r[1]['page'], r[1]['line'])):
    o.append(f"| {r[0]} | {r[1]['page']} {r[1]['line']} | {r[1]['word_key']} | {' | '.join(r[2])} | {r[3]} |")
o.append('\n## Controls: true letter against verdict\n')
conf = defaultdict(Counter)
for r in easy + gctl: conf[r[1]['true_letter']][r[3]] += 1
cols = ['k', 'g', 'o', 'l', 'h', 'd', 'split']
o.append('| true | ' + ' | '.join(cols) + ' |\n|' + '---|' * (len(cols) + 1))
for t in ['k', 'g', 'o', 'l', 'h', 'd']:
    o.append(f'| {t} | ' + ' | '.join(str(conf[t][c]) for c in cols) + ' |')
o.append('\n## Per judge\n')
for n, j in enumerate(J, 1):
    dk = sum(j.get(r[0], ('-',))[0] == 'k' for r in disp)
    gg = sum(j.get(r[0], ('-',))[0] == 'g' for r in gctl)
    ez = sum(j.get(r[0], ('-',))[0] == r[1]['true_letter'] for r in easy)
    miss = sum(1 for i in M if i not in j)
    o.append(f'- J{n}: disputed k {dk}/21, g controls g {gg}/12, easy controls {ez}/30, missing {miss}')
open(out, 'w').write('\n'.join(o) + '\n')
print('\n'.join(o[:7]))
