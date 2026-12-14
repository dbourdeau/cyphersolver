"""Joint pass, detail of the one scanning configuration (divider kept, 5.12 free, word 6 free): which scansion each
word takes, and what the letters of word 6 as read (ت ل ي) would have to be. Run from the main checkout."""
import sys, io, os, contextlib, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import joint2 as J
L, M, AL = J.L, J.M, J.AL
print('تلي in the lexicon:', L.get('تلي'))
g = [J.w1, J.w2, J.w3, J.w4a, J.w5, [AL] * 3, J.w7, J.w8, J.w9, J.w10]
W = [J.words(p, 1) for p in g]; S = [set().union(*[s for _, s in w.values()]) for w in W]
r = M.test(S); c = collections.Counter((p, hist) for p, s, hist in r)
for (p, hist), n in c.most_common(40):
    row = []
    for i, sc in enumerate(hist):
        cand = sorted(((k, w) for w, (k, ss) in W[i].items() if any(x[0] == sc for x in ss)), reverse=True)
        row.append('%s[%s]' % ('/'.join(w for k, w in cand[:5]), sc))
    print(p, '|', ' '.join(row))
# word 6 restricted to x-l-y / t-l-y shapes
for name, pat in [('word 6 = ت + any + ي', ['ت', AL, 'ي']), ('word 6 = any + ل + ي', [AL, 'ل', 'ي']), ('word 6 = ت + ل + any', ['ت', 'ل', AL]), ('word 6 = [تب] ل ي', ['تبنثي', 'ل', 'ي'])]:
    s = g[:]; s[5] = pat; J.run(name, s)
