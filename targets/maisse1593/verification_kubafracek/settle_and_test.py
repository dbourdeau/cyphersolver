"""Build settled_transcription.tsv from the blind file, the existing transcription and corrections.tsv, then apply the key.
Usage: python -I -B settle_and_test.py            (paths are relative to this file; prints the figures quoted in NOTES.md)
Existing transcription, key, copy text and alignment = ../beling_2026-11-12/ (the state before the main files were changed on 25 Dec 2026)."""
import sys, io, difflib, collections, contextlib, math
from pathlib import Path
H = Path(__file__).resolve().parent; B = H.parent / 'beling_2026-11-12'
sys.path.insert(0, str(B / 'scripts'))
import full_decrypt as fd
ns = {}
argv, sys.argv = sys.argv, ['compare.py', str(B), str(H / 'blind_transcription.txt')]
with contextlib.redirect_stdout(io.StringIO()): exec((H / 'compare.py').read_text(encoding='utf-8'), ns)
sys.argv = argv
mine, old = ns['mine'], ns['theirs']
cor = {}
for r in (H / 'corrections.tsv').read_text(encoding='utf-8').splitlines():
    if r.startswith('#') or r.startswith('page\t'): continue
    p = r.split('\t'); cor[(p[0], int(p[1]), int(p[2]))] = (p[5], [] if p[6] == '-' else [None if x == 'None' else x for x in p[6].split()])
raw = {(p[0], int(p[1])): p[2].split() for p in (r.split('\t') for r in (H / 'blind_transcription.txt').read_text(encoding='utf-8').splitlines() if r.strip() and not r.startswith('#'))}
crossed = {}   # shape_sort.tsv counts every token of the blind line; struck tokens (-x) are dropped here as in compare.py
for r in (H / 'shape_sort.tsv').read_text(encoding='utf-8').splitlines():
    p = r.split('\t')
    if len(p) == 7 and p[6] == 'crossed': crossed[(p[2], int(p[3]), sum(ns['sign'](t) != '' for t in raw[(p[2], int(p[3]))][:int(p[4])]))] = 'yy+' if p[0] == 'P' else '6b+'
settled = {}; used = set()
for k in sorted(set(mine) | set(old), key=ns['order']):
    a, b = mine.get(k, []), old.get(k, []); out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal': seg = a[i1:i2]
        elif (*k, i1) in cor and not (k == ('406r', 13)):
            used.add((*k, i1)); v, seg = cor[(*k, i1)]
            seg = list(seg) if v in ('blind', 'other') else ['y?' if x == 'y' else x for x in b[j1:j2]]
        else: seg = [x if x == 'yu' else y for x, y in zip(a[i1:i2], b[j1:j2])] if i2 - i1 == j2 - j1 else b[j1:j2]
        if i2 - i1 == len(seg): seg = [crossed.get((*k, i1 + n), x) for n, x in enumerate(seg)]
        out += seg
    settled[k] = out
assert used == set(cor), set(cor) - used
with open(H / 'settled_transcription.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Settled reading of the cipher lines: blind_transcription.txt and beling/transcription, differences decided in corrections.tsv.\n'
            '# Names of beling/catalogue, plus: yu = u-headed y (o); y = v-headed y; y? = y whose head was not sorted; yy+ = crossed yy (mm); 6b+ = 6b with a bar on top (nn).\n'
            '# Open places keep the existing sign. page<TAB>line<TAB>signs\n')
    for (pg, n), s in settled.items(): f.write(f'{pg}\t{n}\t{" ".join("[?]" if x is None else x for x in s)}\n')
key = {s: (None if v == '?' else '' if v == 'null' else v) for s, v in fd.load('key/key_full.tsv').items()}
for r in (B / 'key/construction_overrides.tsv').read_text(encoding='utf-8').splitlines():
    if r.strip() and not r.startswith('#'): p = r.split('\t'); key[p[0]] = p[1]
pairs = {tuple(s.split(' ')) for s in key if s and ' ' in s}
key.update({'yu': 'o', 'y?': 'o', '10u': '10' and key['10'], 'yy+': key['yy'], '6b+': key['6b'], 's6': key['Cloop'], 'Dl': key['curl']})
new = dict(key); new.update({'y': 'y', 'yy+': 'mm', '6b+': 'nn'})
PG = {'406': ('406r', '406v'), '410': ('410r', '410v', '411r', '411v')}
def toks(src, L):
    t = [(f'{pg}.{n}', x) for (pg, n), s in sorted(src.items(), key=lambda kv: ns['order'](kv[0])) if pg in PG[L] and (pg, n) != ('406r', 13) for x in s]
    out = []; i = 0
    while i < len(t):
        if i + 1 < len(t) and (t[i][1], t[i + 1][1]) in pairs: out.append((t[i][0], t[i][1] + ' ' + t[i + 1][1])); i += 2
        else: out.append(t[i]); i += 1
    return out
def align(tk, K, T):
    D = ''.join('\x00' if K.get(s) is None else K[s] for _, s in tk)
    bl = difflib.SequenceMatcher(None, D, T, autojunk=False).get_matching_blocks()
    S = set(); [S.update(range(x.b, x.b + x.size)) for x in bl]
    return D, sum(x.size for x in bl), S
print(f'corrections: {len(cor)} places,', dict(collections.Counter(v for v, _ in cor.values())))
cover = {}
for L in ('406', '410'):
    T, _ = fd.full_copy(L)
    for name, src, K in (('existing', old, key), ('blind', mine, key), ('settled', settled, key), ('settled, 3 new values', settled, new)):
        D, m, S = align(toks(src, L), K, T); cover[(L, name)] = S
        print(f'{L} {name:22s} letters {len(D)} unknown {D.count(chr(0))} matched {m} ({m/len(D):.4f}); copy letters covered {len(S)}/{len(T)}')
def runs(S, T, n=2):
    r = []
    for i in sorted(S):
        if r and i == r[-1][-1] + 1: r[-1].append(i)
        else: r.append([i])
    return '; '.join(f'{T[max(0,x[0]-5):x[0]]}[{T[x[0]:x[-1]+1]}]{T[x[-1]+1:x[-1]+6]}' for x in r if len(x) >= n)
for L in ('406', '410'):
    T, _ = fd.full_copy(L); a, c = cover[(L, 'existing')], cover[(L, 'settled, 3 new values')]
    print(f'{L} copy letters newly matched {len(c-a)}, no longer matched {len(a-c)}')
    print('  new (runs of 2+):', runs(c - a, T)); print('  lost (runs of 2+):', runs(a - c, T))
with open(H / 'copy_letters_changed.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Copy letters [in brackets] that the settled reading with the 3 new values matches and the existing one does not (gained), or the reverse (lost).\n# The decryption and the copy text are unspaced, so these are letter runs, not a word count.\nletter\tchange\tcopy text\n')
    for L in ('406', '410'):
        T, _ = fd.full_copy(L); a, c = cover[(L, 'existing')], cover[(L, 'settled, 3 new values')]
        for lab, S in (('gained', c - a), ('lost', a - c)):
            for x in filter(None, runs(S, T, 1).split('; ')): f.write(f'{L}\t{lab}\t{x}\n')
# what the copy has where the sign itself is masked (it has no value, so it cannot steer the alignment)
def masked(sign, L, src=settled):
    T, _ = fd.full_copy(L); tk = toks(src, L); d = []; own = []
    for i, (_, s) in enumerate(tk):
        for ch in ('\x00' if s in sign or key.get(s) is None else key[s]): d.append(ch); own.append(i)
    got = {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ''.join(d), T, autojunk=False).get_opcodes():
        for k in range(i1, i2):
            if tk[own[k]][1] in sign: got[own[k]] = T[j1:j2] if tag == 'replace' and i2 - i1 == 1 else f'({T[j1:j2]})' if tag == 'replace' else '-'
    return [(tk[i][0], tk[i][1], got.get(i, '-')) for i in range(len(tk)) if tk[i][1] in sign]
def fisher(a, n1, b, n2):
    k = a + b; return sum(math.comb(n1, x) * math.comb(n2, k - x) for x in range(a, min(n1, k) + 1)) / math.comb(n1 + n2, k)
def show(group, test):
    rows = masked(group, '406') + masked(group, '410')
    for s in group:
        c = collections.Counter(g for _, x, g in rows if x == s); print(f'  {s}: n={sum(c.values())}  ' + ' '.join(f'{k}:{v}' for k, v in c.most_common(12)))
        if sum(c.values()) <= 12: print('     ' + '; '.join(f'{a}={g}' for a, x, g in rows if x == s))
    s, o, want = test
    f = lambda x: (sum(g in want for _, y, g in rows if y == x), sum(y == x for _, y, _ in rows))
    (a, n1), (b, n2) = f(s), f(o)
    print(f'  copy has {"/".join(want)}: {s} {a}/{n1}, {o} {b}/{n2}; chance of this split or better if the labels are shuffled {fisher(a, n1, b, n2):.2g}')
print('masked: the two y shapes'); show(('yu', 'y'), ('yu', 'y', ('o',))); show(('y', 'yu'), ('y', 'yu', ('y', 'i')))
print('masked: crossed and uncrossed yy'); show(('yy+', 'yy'), ('yy+', 'yy', ('mm', '(mm)')))
print('masked: 6b with and without a bar'); show(('6b+', '6b'), ('6b+', '6b', ('nn', 'nne')))
print('masked: other signs'); 
for s in ('1', '4', 'a~', 'curl', 'Dot', 'Cloop', 'cdot', 'eps'):
    rows = masked((s,), '406') + masked((s,), '410'); c = collections.Counter(g for *_, g in rows)
    print(f'  {s}: n={len(rows)}  ' + ' '.join(f'{k}:{v}' for k, v in c.most_common(14)))
    if len(rows) <= 34: print('     ' + '; '.join(f'{a}={g}' for a, _, g in rows))
