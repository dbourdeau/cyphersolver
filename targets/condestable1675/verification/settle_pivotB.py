"""Pivot = reader B. Naming unified to the training names (reader A's): where B's group and A's aligned group are the
same sign under two names (pairs below), A's name is used; marks above dropped; '?' dropped; '|' as point.
Usage: python3 -I settle_pivotB.py A.tsv B.tsv OUT.tsv LOG.tsv"""
import sys, re, difflib
PAIRS = {('e', '#cbar'), ('~x', '#Abar'), ('f', 'j'), ('#theta', '#obar'), ('z', '~z'), ('f', 'f')}
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or l.startswith('#'): continue
        d[(f[0], f[1], int(f[2]))] = (f, re.findall(r'\{[^}]*\}|\S+', f[3]))
    return d
def c(t): return t.replace('?', '') if t != '??' else t
def base(t): return c(t).replace('^', '')
A, B = load(sys.argv[1]), load(sys.argv[2]); out = open(sys.argv[3], 'w'); log = open(sys.argv[4], 'w'); n = 0
for k in sorted(B, key=lambda k: (k[0], k[1], k[2])):
    f, bt = B[k]; at = A.get(k, (None, []))[1]
    bg = [t for t in bt if not t.startswith('{')]; ag = [t for t in at if not t.startswith('{')]
    sm = difflib.SequenceMatcher(None, [base(x) for x in bg], [base(x) for x in ag], autojunk=False)
    m = {}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'replace' and i2 - i1 == j2 - j1:
            for i, j in zip(range(i1, i2), range(j1, j2)):
                b0, a0 = base(bg[i]).lstrip('~'), base(ag[j]).lstrip('~')
                bt0, at0 = base(bg[i]), base(ag[j])
                if (bt0, at0) in PAIRS: m[i] = 'f' if at0 == 'j' else ('#theta' if at0 == '#obar' else at0)
    res = []; gi = 0
    for t in bt:
        if t.startswith('{'): res.append(t); continue
        v = m.get(gi, base(t))
        if v in ('|', '(', ')'): v = '.'
        if v == 'z': v = '~z'
        if gi in m: n += 1; log.write(f'{k[0]}\t{k[1]}\t{k[2]}\t{gi}\t{t}\t{v}\tnaming unified to A\n')
        res.append(v); gi += 1
    out.write('\t'.join(f[:3] + [' '.join(res)]) + '\n')
print('naming unifications', n, file=sys.stderr)
