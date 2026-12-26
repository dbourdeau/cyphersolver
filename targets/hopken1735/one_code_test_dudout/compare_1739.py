"""Is the first Höpken-Carlson code of R0003581 (1735-38) the code of R0003582 (1739)? See PROTOCOL.md (hashed before this was run).
Needs the files of PR #3553 in ../verification_kubafracek/ . Standard library only. Run: python targets/hopken1735/one_code_test_dudout/compare_1739.py"""
import pathlib, random, re, unicodedata, sys
from collections import Counter
H = pathlib.Path(__file__).resolve().parent; T = H.parent.parent
def rows(p, skip='#'):
    return [l.split('\t') for l in p.read_text(encoding='utf-8').splitlines() if l and not l.startswith(skip)]
def strict(s):
    s = unicodedata.normalize('NFD', s.lower()); s = re.sub(r'[^a-z]', '', s)
    return re.sub('[uw]', 'v', s)
def loose(s):
    s = strict(s).translate(str.maketrans('yjcqz', 'iikks'))
    return re.sub(r'(.)\1+', r'\1', s)
# 1735-38 tables
K35 = {r[0]: r[1] for r in rows(T/'hopken1735/contributor_kvant/nyckel_full.tsv')[1:] if len(r) > 1 and r[1] and r[1] != '<NULL>'}
V = T/'hopken1735/verification_kubafracek'
ADD = {r[0]: r[2] for r in rows(V/'key_additions.tsv')[1:]}
OLD = {r[0]: r[1] for r in rows(V/'key_additions.tsv')[1:]}
K35P = {**K35, **ADD}
# 1739 table, glosses of R0003582 only
G39, SRC = {}, {}
def put(c, v, s):
    if loose(v) and c not in G39: G39[c] = v; SRC[c] = s
A = T/'hopken1739'
for r in rows(A/'addendum_2026-12-21_williams/key_final.tsv')[1:]:
    if r[2].startswith('gloss 248R'): put(r[0], r[1], 'Williams')
for r in rows(A/'prabal_addendum/key_swedish.tsv')[1:]:
    if r[2] == 'swedish_gloss' and 'carried' not in '\t'.join(r[3:]): put(r[0], r[1], 'Gupta')
for r in rows(A/'addendum_2026-12-02/key_corrected.tsv')[1:]:
    if '[?]' not in r[1] and r[4] != 'unresolved': put(r[0], r[1], 'WAINUT')
def cls(a, b):
    a, b = loose(a), loose(b)
    return 'same' if a == b else 'nested' if a in b or b in a else 'different'
def m1(k, g, codes=None):
    return Counter(cls(k[c], g[c]) for c in k if c in g and (codes is None or c in codes))
def show(n, c):
    t = sum(c.values()); return f'{n}: common {t}; same {c["same"]} ({100*c["same"]/max(t,1):.1f}%), nested {c["nested"]}, different {c["different"]}'
def perm(g, rnd):
    ks, vs = list(g), list(g.values()); rnd.shuffle(vs); return dict(zip(ks, vs))
out = [f'K35 {len(K35)} codes, K35+ {len(K35P)}, G39 {len(G39)} ({dict(Counter(SRC.values()))})']
chg = {c for c in ADD if c in K35}; new = {c for c in ADD if c not in K35}
out += [show('M1 K35 x G39', m1(K35, G39)), show('M1 K35+ x G39', m1(K35P, G39)),
        show('   changed codes, value of 5 Dec', m1(K35, G39, chg)), show('   changed codes, value of #3553', m1(K35P, G39, chg)),
        show('   new codes of #3553', m1(K35P, G39, new)), show('   codes left alone by #3553', m1(K35, G39, set(K35) - chg))]
rnd = random.Random(1); s = [m1(K35P, perm(G39, rnd))['same'] for _ in range(1000)]
out.append(f'   K35+ x permuted G39, 1000 times: same mean {sum(s)/1000:.1f}, max {max(s)}')
# M2
W = [r for r in rows(V/'gloss_compare.tsv')[1:] if r[3] != '-']
def val(k, g):
    v = k.get(g[:4]); return None if v is None else v + (g[g.index('+')+1:] if '+' in g else '')
def exact(k):
    n = cov = 0; miss = []
    for r in W:
        vs = [val(k, g) for g in r[4].split()]
        if None in vs: miss.append((r, None)); continue
        cov += 1; d = ''.join(vs)
        if loose(d) == loose(r[3]): n += 1
        else: miss.append((r, d))
    return n, cov, miss
ng = sum(len(r[4].split()) for r in W)
for nme, k in (('G39 alone (never saw R0003581)', G39), ('K35 of 5 Dec', K35), ('K35+ (fitted here, no test)', K35P)):
    n, cov, _ = exact(k); g = sum(x[:4] in k for r in W for x in r[4].split())
    out.append(f'M2 {nme}: groups valued {g}/{ng} ({100*g/ng:.1f}%); words exact {n}/{len(W)} ({100*n/len(W):.1f}%); of the {cov} words with every group valued {100*n/max(cov,1):.1f}%')
rnd = random.Random(1); s = [exact(perm(G39, rnd))[0] for _ in range(1000)]
b = exact(G39)[0]; m = m1(K35P, G39)
out.append(f'   permuted G39, 1000 times: mean {sum(s)/1000:.1f}, best {max(s)} ({100*max(s)/len(W):.1f}%)')
ok = 100*b/len(W) >= 50 and 100*(b-max(s))/len(W) >= 30 and m['same']/sum(m.values()) >= .8
out.append('Decision of PROTOCOL.md: ' + ('one code SUPPORTED' if ok else 'NOT shown'))
o = ['code\tvalue_5dec\tvalue_3553\tvalue_1739\tsource_1739\tclass_5dec\tclass_now\twords_3553']
WD = {r[0]: r[3] for r in rows(V/'key_additions.tsv')[1:]}
for c in sorted(set(K35P) & set(G39)):
    o.append('\t'.join([c, K35.get(c, '-'), ADD.get(c, '-'), G39[c], SRC[c], cls(K35[c], G39[c]) if c in K35 else '-', cls(K35P[c], G39[c]), WD.get(c, '-')]))
(H/'codes.tsv').write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
(H/'compare_1739.out').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
sys.stdout.reconfigure(encoding='utf-8'); print('\n'.join(out))
if '-v' in sys.argv:
    for r, d in exact(G39)[2]:
        if d is not None: print(r[0], r[1], r[3], '<-', d, r[4])
