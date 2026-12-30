"""Word count of the letter of 13 May 1771: signs decoded with key.tsv against the clear line of the time.

    python3 scripts/count_words.py            compare with the published decryption.txt and words.tsv
    python3 scripts/count_words.py --write    write them

Alignment as in the frozen commun.py; l = ł. A word cut by a line end, or written in two pieces, counts once.
"""
import collections, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from commun import lire, norm, nw
D = pathlib.Path(__file__).resolve().parent.parent
cons, clear = lire(D / 'mesure/consensus.tsv'), lire(D / 'mesure/clair_final.tsv')
key = dict(l.split('\t') for l in (D / 'key.tsv').read_text(encoding='utf-8').splitlines() if '\t' in l and not l.startswith(('#', 'sign\t')))
fl = lambda s: s.replace('ł', 'l')
# (line, word number in the clear line) of a piece that belongs to the word before it
JOIN = {('s35_L03', 1), ('s35_L08', 4), ('s35_L10', 1), ('s35_L13', 1), ('s36_L01', 2), ('s36_L02', 1), ('s36_L02', 8), ('s36_L09', 1)}
# words where decoded signs and clear line differ, judged by hand (line, number of the first piece): class, note
LOOKED, DIFFER, CLEAR = 'agree, sign settled on the image', 'signs and clear line differ', 'needs the clear line'
HAND = {
 ('s35_L12', 1): (LOOKED, 'first sign: J* (copy A), U* (copy B); J* on the image'),
 ('s36_L09', 10): (LOOKED, 'last sign: C** (A), C* (B); C* on the image'),
 ('s35_L02', 1): (DIFFER, 'spelling'), ('s35_L03', 3): (DIFFER, 'upewniaiąc'), ('s35_L04', 4): (DIFFER, 'maią; the two copies of the clear line differ (maias, maią)'),
 ('s35_L05', 5): (DIFFER, 'spelling'), ('s35_L09', 4): (DIFFER, 'ons'), ('s35_L15', 4): (DIFFER, 'ichm:; the two copies of the clear line differ (ichm, ichmy)'),
 ('s35_L15', 5): (DIFFER, 'obydway'), ('s36_L02', 7): (DIFFER, 'abbreviation in the signs'),
 ('s36_L02', 10): (DIFFER, 'iusz, if the last sign is U; both copies have U* with a doubt mark, which gives iusi'),
 ('s36_L08', 2): (DIFFER, 'spelling'), ('s36_L08', 4): (DIFFER, 'spelling'),
 ('s36_L08', 9): (DIFFER, 'mieux, if the last sign is a small X (copy B; copy A could not name it)'),
 ('s36_L08', 10): (DIFFER, 'instruit; the clear line is blotted after in'),
 ('s35_L02', 10): (CLEAR, 'first sign r**, clear, gives u'), ('s35_L04', 5): (CLEAR, 'two signs under a stain'), ('s35_L05', 11): (CLEAR, 'crowded sign'),
 ('s35_L07', 2): (CLEAR, 'signs give at'), ('s35_L08', 9): (CLEAR, 'sign closed on the right, not classed'), ('s35_L12', 10): (CLEAR, 'signs give Cas-tess'),
 ('s35_L15', 3): (CLEAR, 'no sign for the second o'), ('s35_L15', 7): (CLEAR, 'number of dots undecided'), ('s36_L01', 3): (CLEAR, 'no sign for the second z'),
 ('s36_L02', 6): (CLEAR, 'number of dots undecided'), ('s36_L04', 7): (CLEAR, 'number of dots undecided'), ('s36_L06', 5): (CLEAR, 'signs give dlęgo'),
}
words, dec = [], []
for L in cons:
    toks = cons[L].split()
    dec.append(L + '\t' + ''.join(' ' if x == '/' else key.get(x, '?') for x in toks))
    d = [key.get(x, '?') for x in toks if x != '/']
    w = clear[L].split(); g = []; own = []
    for k, t in enumerate(w):
        for c in norm(t): g.append(fl(c)); own.append(k)
    al = {k: ['', True] for k in range(len(w))}; last = 0
    for i, j in nw(d, g):
        k = last = own[j] if j is not None else last
        al[k][0] += d[i] if i is not None else '_'
        if i is None or j is None or d[i] != g[j]: al[k][1] = False
    for k, t in enumerate(w):
        if (L, k + 1) in JOIN:
            p = words[-1]; p[2] += ('-' if p[0] != L else '') + al[k][0]; p[3] += ('-' if p[0] != L else ' ') + t; p[4] &= al[k][1]
        else: words.append([L, k + 1, al[k][0], t, al[k][1]])
out = ['line\tno\tsigns decoded (_ = no sign, ? = undecided)\tclear line\tclass\tnote']; n = collections.Counter(); raw = 0
for L, k, s, t, same in words:
    c, note = ('agree', '') if same else HAND.pop((L, k))
    n[c] += 1
    raw += c == 'agree' or (c == DIFFER and '?' not in s and (L, k) != ('s36_L02', 10))
    out.append('\t'.join((L, str(k), s, t, c, note)))
assert not HAND, HAND
N = len(words); a, b, d_, c_ = n['agree'], n[LOOKED], n[DIFFER], n[CLEAR]
pc = lambda x: f'{x}/{N} = {x / N:.3f}'
print('words', N, dict(n))
print('signs and clear line agree           ', pc(a + b))
print('signs alone, consensus of the copies ', pc(raw))
print('signs alone, 4 signs settled on image', pc(a + b + d_))
print('agree, or given by the clear line    ', pc(a + b + c_))
print('given by the signs or the clear line ', pc(a + b + c_ + d_))
files = {'decryption.txt': '# mesure/consensus.tsv decoded sign by sign with key.tsv, nothing corrected; ? = sign undecided or without a value; u = u/v, i = i/j, l = l/ł\n' + '\n'.join(dec) + '\n', 'words.tsv': '\n'.join(out) + '\n'}
for f, x in files.items():
    if '--write' in sys.argv: (D / f).write_text(x, encoding='utf-8', newline='\n')
    else:
        same = (D / f).read_text(encoding='utf-8') == x
        print(f, 'identical' if same else 'DIFFERENT')
        if not same: sys.exit(1)
