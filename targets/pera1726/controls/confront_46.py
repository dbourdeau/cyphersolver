"""The reading of media 45 as committed in e9922f3f4f2 (mots-45.tsv, key-before-media-46.tsv) against the clear draft on media 46 (clair-46.tsv).
Not planned in PREREG-2. Usage : python3 -I -B confront_46.py <controls>"""
import sys, os, collections, importlib.util
d = sys.argv[1]; F = lambda n: os.path.join(d, n)
sp = importlib.util.spec_from_file_location('m', F('mesure.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
R = lambda n: [l.rstrip('\n').split('\t') for l in open(F(n), encoding='utf-8') if l[0] != '#']
read, clear = R('mots-45.tsv'), R('clair-46.tsv')
assert len(read) == len(clear) == 28
res = collections.Counter()
for r, c in zip(read, clear):
    a, b = r[0].split(), c[0].split(); assert b[:len(a)] == a, (r, c)
    w = c[1].replace('/', ''); got = r[1].split('(')[0]
    ok = 'open' if r[2] == 'U' else 'right' if m.norm(got) == m.norm(w) else 'right as far as media 45 goes' if len(b) > len(a) and m.norm(w).startswith(m.norm(got)) else 'WRONG'
    res[r[2], ok] += 1
    print('%-34s read %-18s class %s  clear %-16s %s' % (r[0], r[1], r[2], w, ok))
print('words by class', dict(res))
K = {r[0]: r for r in (l.rstrip('\n').split('\t') for l in open(F('key-before-media-46.tsv'), encoding='utf-8'))}
g = collections.Counter(); diff = []
for (r, c) in zip(read, clear):
    for x, v in list(zip(c[0].split(), c[1].split('/')))[:len(r[0].split())]:
        b = K[x][2].split(',')[0] if x in K else 'open'
        same = x in K and m.norm(K[x][1]) == m.norm(v)
        g[b, 'same' if same else 'differs' if x in K else 'open'] += 1
        if x in K and not same: diff.append((x, K[x][1], v))
print('groups of media 45', sum(g.values()), dict(g), 'differs:', diff)
ext = clear[-1][0].split()[4:]
print('6 groups of media 46, key before', ' '.join(K[x][1] if x in K else '<' + x + '>' for x in ext), '; all glossed', all(x in K and K[x][2] == 'gloss' for x in ext))
