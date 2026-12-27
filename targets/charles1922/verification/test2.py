"""Criterion 2 (post hoc). usage: test2.py transcription.tsv lexicon.txt key.tsv section shelfmark..."""
import sys, random, runpy
tr, lexf, kf, sec = sys.argv[1:5]; want = sys.argv[5:]
sys.argv = ['test.py', tr, lexf, '.', kf, 'NONE']
import io, contextlib, os
src = open(os.path.join(os.path.dirname(os.path.abspath(kf if '/' not in kf else tr)), 'test.py'), encoding='utf-8').read().split("\nkeys = {}")[0]
ns = {}; exec(src, ns)
K = ns['load'](kf); k = K.get(sec) or K.get('')
LEX, MAXL, look, letters = ns['LEX'], ns['MAXL'], ns['look'], ns['letters']

def score2(k, runs):
    c = t = 0
    for _, _, gr in runs:
        s = ''; one = []
        for x in gr:
            v = look(k, x) or '.'
            s += v; one += [len(v) == 1 and v != '.'] * len(v)
        n = len(s); t += sum(one)
        best = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            b = best[i + 1]
            for l in range(4, min(MAXL, n - i) + 1):
                g = sum(one[i:i + l])
                if g >= 3 and s[i:i + l] in LEX and g + best[i + l] > b: b = g + best[i + l]
            best[i] = b
        c += best[0]
    return c / max(t, 1)

for sm in want:
    r = random.Random(2712); s0 = score2(k, letters[sm]); top = 0
    a = [c for c in k if len(k[c]) == 1]; b = [c for c in k if len(k[c]) > 1]
    for _ in range(200):
        q = {}
        for grp in (a, b):
            v = [k[c] for c in grp]; r.shuffle(v); q.update(zip(grp, v))
        top = max(top, score2(q, letters[sm]))
    print(f'{sm} {kf.split("/")[-1]} score2 {s0:.3f} best shuffled {top:.3f} {"ACCEPTED" if s0 >= .4 and s0 >= top + .2 else "-"}')
    for run, ctx, gr in letters[sm]:
        print('   ', run, '|', ctx, '|', ' '.join(look(k, x) or '<' + x + '>' for x in gr))
