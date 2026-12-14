"""Build code W v2 = 1757 index + sibling values (key/W_sibling_values.tsv, 14 Nov 2026) + Levis 1759 additions;
optionally decode a range of the Levis figures (groups not in the 1757 index are marked with a degree sign).
Usage: python3 -I build_v2.py KEY1757 SIBLINGS ADDITIONS FIGURES OUTDIR [from_page.line to_page.line]"""
import sys, csv
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from align_w2 import load_key, norm
keyp, sibp, addp, figp, out = sys.argv[1:6]
k = load_key(keyp)
sib = {}
for line in open(sibp, encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    p = line.rstrip('\n').split('\t')
    if p[0].isdigit(): sib[p[0]] = (norm(p[1]), p[2] if len(p) > 2 else '', p[3] if len(p) > 3 else '')
lev = {}
for line in list(open(addp, encoding='utf-8'))[1:]:
    p = line.rstrip('\n').split('\t'); lev[p[0]] = (p[1], p[2], p[4])
rows = []
for g in sorted(set(lev) | set(sib), key=int):
    if g in k: continue
    s = sib.get(g); l = lev.get(g)
    if s and not [o for o in s[2].split() if not o.startswith('W1759-11-10')]:
        s = None  # the sibling value rests only on this same letter (p. 307): not an independent witness
    if s and l:
        a_, b_ = sorted((s[0], l[0]), key=len)
        agree = a_ == b_ or (b_.startswith(a_) and len(b_) - len(a_) == 1)  # e.g. tre/tres, arme/armee
        val = s[0] if agree else ''
        grade = 'several witnesses (Levis 1759 and 1756-58 siblings agree)' if agree else 'conflict (Levis 1759 vs siblings)'
        src = f"siblings: {s[0]} ({s[2]}); Levis: {l[0]} ({l[1]})"
    elif l:
        val, grade, src = l[0], l[1] + ' (Levis 1759 only)', l[2]
    else:
        val, grade, src = s[0], 'upstream sibling value (14 Nov 2026)', s[2]
    rows.append((g, val, grade, src))
with open(f'{out}/W_v2_table_additions.tsv', 'w', encoding='utf-8', newline='') as f:
    f.write('group\tvalue\tgrade\tevidence\n')
    for r in rows: f.write('\t'.join(r) + '\n')
T = dict(k); T.update({g: v for g, v, gr, _ in rows if v})
print('1757:', len(k), 'added:', sum(1 for r in rows if r[1]), 'total:', len(T))
if len(sys.argv) > 7:
    a = tuple(map(int, sys.argv[6].split('.'))); b = tuple(map(int, sys.argv[7].split('.')))
    for line in open(figp, encoding='utf-8'):
        if line.startswith('#'): continue
        p, n, gs = line.rstrip('\n').split('\t')
        if a <= (int(p), int(n)) <= b:
            print(p, n.rjust(2), ' '.join((T.get(x) or '[' + x + ']') + ('' if x in k else '°') for x in gs.split()))
