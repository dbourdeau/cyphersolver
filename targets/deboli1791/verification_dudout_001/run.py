"""Despatch 001 (4 Jan 1791) against its decipherment ZbPop 421 k. 113-114: the three measurements of PROTOCOL.md, then the alignment.
Run from targets/deboli1791:  cc -O2 -o verification_dudout_001/align_dp verification_dudout_001/align_dp.c && python3 verification_dudout_001/run.py
Keys: A = commonest code-A value of align/pairs_all.tsv (same rule as scripts/decode_019.py of PR #3555); K4 = ../deboli1788/key_K4.tsv."""
import re, random, subprocess, collections, glob, os
D = 'verification_dudout_001/'
PUNCT = {'1786': ',', '1785': ';', '1775': '.', '1782': '.', '1778': ':', '1780': '(', '1781': ')', '1788': '', '1783': '', '1784': ''}
def key_a():
    k = collections.defaultdict(collections.Counter)
    for l in open('align/pairs_all.tsv', encoding='utf8'):
        if l[0] == '#': continue
        _, code, g, v = l.rstrip('\n').split('\t')
        if code == 'A' and v not in ('?', '-', ''):
            k[g][v.replace('[?]', '').strip()] += 1 if '[?]' in v else 1.01
    return {g: c.most_common(1)[0][0].split(' [')[0].strip() for g, c in k.items()}
def key_k4():
    d = {}
    for l in open('../deboli1788/key_K4.tsv', encoding='utf8'):
        f = l.rstrip('\n').split('\t')
        if l[0] != '#' and len(f) > 1 and f[1] not in ('', '·'): d[f[0]] = f[1].split('|')[0]
    return d
A, K = key_a(), key_k4()
T = str.maketrans('ąćęłńóśźżyj', 'acelnoszzii')
nm = lambda s: re.sub('[^a-z]', '', s.lower().translate(T))
def clean(f):
    t = ''
    for l in open(f, encoding='utf8'):
        if l[0] in '#{' or not l.strip(): continue
        t += re.sub(r'^L\d+: ', '', l) + ' '
    return nm(re.sub(r'\{[^}]*\}|\[[^\]]*\]', '', t))
C = clean(D + 'clear_k113-114_copy1.txt').replace('bezdaisciaad', 'bezdoisciaad')
G = [x for l in open('transcription/groups_001.txt') if l[0] != '#' for x in l.split()]
def val(g, ks):
    if g in PUNCT: return 'P'
    for x in (g, re.sub('[a-z]$', '', g)):
        for k in ks:
            if x in k and nm(k[x]): return '=' + nm(k[x])
    return '?'
def al(vs, c, free):
    o = subprocess.run([D + 'align_dp', str(int(free))], input=c + '\n%d\n' % len(vs) + '\n'.join(vs), capture_output=True, text=True).stdout.split('\n')
    return float(o[0]), [tuple(map(int, x.split())) for x in o[1:1 + len(vs)]]
def score(vs, sp, c, sel=None):
    ok = t = 0
    for i, (v, (s, l)) in enumerate(zip(vs, sp)):
        if s < 0 or v[0] != '=' or (sel is not None and i not in sel): continue
        t += 1; ok += c[s:s + l] == v[1:]
    return ok, t, ok / max(1, t)
def shuf(types, rnd):
    k = sorted(types); v = [types[x] for x in k]; rnd.shuffle(v); return dict(zip(k, v))
rnd = random.Random(421039)
P = lambda *a: print(*a, flush=True)
# M1
vs = [val(g, (A,)) for g in G]; cost, sp = al(vs, C, 1); r = score(vs, sp, C)
ins = [i for i, (s, l) in enumerate(sp) if s >= 0]; z0, z1 = ins[0], ins[-1] + 1
ty = {g: v for g, v in zip(G, vs) if v[0] == '='}; c1 = []
for _ in range(200):
    d = shuf(ty, rnd); w = [d.get(g, v) for g, v in zip(G, vs)]; c1.append(score(w, al(w, C, 1)[1], C)[2])
wr = {}
for f in sorted(glob.glob('transcription/zbpop421_*_clear*.txt')):
    x = clean(f)[:len(C)]; wr[os.path.basename(f)] = round(score(vs, al(vs, x, 1)[1], x)[2], 3)
P('M1 key A, free start: %d of %d = %.3f; zone groups %d-%d; 200 shuffles mean %.3f best %.3f; other clears' % (r + (z0, z1 - 1, sum(c1) / 200, max(c1))), wr)
# M2
Z = G[z0:z1]; av = [val(g, (A,)) for g in Z]; vs = [val(g, (A, K)) for g in Z]; _, sp2 = al(vs, C, 0)
sel = {i for i in range(len(Z)) if av[i] == '?' and vs[i][0] == '='}
r = score(vs, sp2, C, sel); ty = {Z[i]: vs[i] for i in sel}; c2 = []
for _ in range(200):
    d = shuf(ty, rnd); w = [d.get(g, v) for g, v in zip(Z, vs)]; c2.append(score(w, al(w, C, 0)[1], C, sel)[2])
P('M2 K4-only groups: %d of %d = %.3f; %d types; 200 shuffles mean %.3f best %.3f; whole zone A+K4 %d of %d = %.3f' % (r + (len(ty), sum(c2) / 200, max(c2)) + score(vs, sp2, C)))
# M3
cut = round(.6 * len(Z)); cc = sp2[cut][0]
tr = vs[:cut]; _, st = al(tr, C[:cc], 0); ex = [tr[i][0] == '=' and C[s:s + l] == tr[i][1:] for i, (s, l) in enumerate(st)]
let = [i for i in range(cut) if tr[i] != 'P']; cnt = collections.defaultdict(collections.Counter)
for a, i in enumerate(let):
    if 0 < a < len(let) - 1 and ex[let[a - 1]] and ex[let[a + 1]] and st[i][1] > 0: cnt[Z[i]][C[st[i][0]:sum(st[i])]] += 1
Lk = {g: c.most_common(1)[0][0] for g, c in cnt.items()}
te = Z[cut:]; ct = C[cc:]; w = ['P' if g in PUNCT else '=' + Lk[g] if g in Lk else '?' for g in te]
s3 = al(w, ct, 0)[1]; r = score(w, s3, ct); ty = {g: v for g, v in zip(te, w) if v[0] == '='}; c3 = []
for _ in range(200):
    d = shuf(ty, rnd); x = [d.get(g, v) for g, v in zip(te, w)]; c3.append(score(x, al(x, ct, 0)[1], ct)[2])
P('M3 key learned on groups %d-%d (%d types), alone on the last %d groups: %d of %d = %.3f; 200 shuffles mean %.3f best %.3f' % ((z0, z0 + cut - 1, len(Lk), len(te)) + r + (sum(c3) / 200, max(c3))))
# Product: whole zone, A+K4 corrected by the zone itself (not a measurement)
base = {g: val(g, (A, K)) for g in set(Z)}; V = dict(base)
for it in range(6):
    vs = [V[g] for g in Z]; _, sp = al(vs, C, 0)
    ex = [vs[i][0] == '=' and C[s:s + l] == vs[i][1:] for i, (s, l) in enumerate(sp)]
    let = [i for i in range(len(Z)) if vs[i] != 'P']; cnt = collections.defaultdict(collections.Counter)
    for a, i in enumerate(let):
        if (a == 0 or ex[let[a - 1]]) and (a == len(let) - 1 or ex[let[a + 1]]): cnt[Z[i]][C[sp[i][0]:sum(sp[i])]] += 1
    ch = 0
    for g, c in cnt.items():
        o = V[g][1:] if V[g][0] == '=' else None; b, n = c.most_common(1)[0]
        if b and b != o and n > c.get(o, 0): V[g] = '=' + b; ch += 1
    if not ch: break
vs = [V[g] for g in Z]; _, sp = al(vs, C, 0)
ex = [vs[i][0] == '=' and C[s:s + l] == vs[i][1:] for i, (s, l) in enumerate(sp)]
let = [i for i in range(len(Z)) if vs[i] != 'P']; nb = {}
for a, i in enumerate(let): nb[i] = (a == 0 or ex[let[a - 1]]) and (a == len(let) - 1 or ex[let[a + 1]])
rows = []; occ = collections.defaultdict(list)
for i, g in enumerate(Z):
    s, l = sp[i]; x = C[s:s + l]; old = val(g, (A, K))
    fl = 'punct' if vs[i] == 'P' else 'key' if old != '?' and old[1:] == x else 'framed' if nb[i] and x else 'loose'
    rows.append((z0 + i, g, x if vs[i] != 'P' else PUNCT[g], old[1:] if old[0] == '=' else '', fl))
    if fl == 'framed': occ[g].append((z0 + i, x))
with open(D + 'align_001_k113-114.tsv', 'w', encoding='utf8', newline='\n') as f:
    f.write('# Despatch 001 (ZbPop 5, 4 Jan 1791), groups %d-%d of transcription/groups_001.txt, against the decipherment ZbPop 421 k. 113-114 (copy 1,\n' % (z0, z1 - 1))
    f.write('# normalised: no diacritics, y and j as i). Automatic alignment, written by run.py. status: key = the clear letters are the value of key A or K4;\n')
    f.write('# framed = other letters, both lettered neighbours exact; loose = neither (the place of the letters is uncertain); punct = punctuation group.\n')
    f.write('# token\tgroup\tclear letters\tvalue in key A / K4\tstatus\n')
    for r_ in rows: f.write('\t'.join(map(str, r_)) + '\n')
P('alignment:', dict(collections.Counter(r_[4] for r_ in rows)), 'of', len(rows))
with open(D + 'values_001_k113-114.tsv', 'w', encoding='utf8', newline='\n') as f:
    f.write('# Values shown by 001 against k. 113-114: framed twice or more with the same letters, and either new (no value in key A or K4) or different from\n')
    f.write('# the older value at more places than the older value fits. Written by run.py. kind\tgroup\tvalue\tolder value\tframed places (token numbers)\n')
    for g, o in sorted(occ.items()):
        c = collections.Counter(x for _, x in o); b, n = c.most_common(1)[0]
        if n < 2: continue
        old = val(g, (A, K)); pl = ','.join(str(t) for t, x in o if x == b)
        if old == '?': f.write(f'new\t{g}\t{b}\t\t{pl}\n')
        elif old[1:] != b and n > sum(1 for r_ in rows if r_[1] == g and r_[4] == 'key'): f.write(f'differs\t{g}\t{b}\t{old[1:]}\t{pl}\n')
