"""98v.10: does the drawn shape of S15 or S17 lean to a letter in the other ciphers of the book?
For every sign of 98v.10: the letters its shape group (docs/ljs51-signs/shape_of.json) has in the other ciphers. As a check on
whether shapes carry any information at all, the 15 undisputed signs are ranked the same way: smoothed count of the true letter's
share in the shape group over the letter's share in all ciphers. Run from the repository root."""
import json, collections, statistics
cat = json.load(open('targets/ljs51corpus/sign_catalogue.json', encoding='utf8'))['chains']
so = json.load(open('docs/ljs51-signs/shape_of.json', encoding='utf8'))['shapes']
key = {s: max(v, key=v.get) for s, v in json.load(open('targets/ljs51corpus/keys_eye/98v.10.json', encoding='utf8'))['key'].items()}
def letter(v):
    c = {k: n for k, n in v['letters'].items() if k not in ('null', 'None')}
    return max(c, key=c.get) if c else None
alll = collections.Counter(); by = collections.defaultdict(collections.Counter)
for ch, labs in cat.items():
    if ch == '98v.10' or ch.startswith('63v.tr'): continue
    for s, v in labs.items():
        l = letter(v); g = so.get(f'{ch}/{s}')
        if not l or len(l) != 1: continue
        alll[l] += 1
        if g: by[str(g[0])][l] += 1
N = sum(alll.values()); L = [l for l, n in alll.items() if n >= 5]
def rank(g):
    c = by[g]; n = sum(c.values()); a = 5
    sc = {l: ((c[l] + a * alll[l] / N) / (n + a)) / (alll[l] / N) for l in L}
    return sorted(sc, key=sc.get, reverse=True), sc, c, n
R = []
for s in sorted(key, key=lambda x: int(x[1:])):
    g = so.get('98v.10/' + s)
    if not g: print(s, key[s], 'shape found in no other cipher'); continue
    r, sc, c, n = rank(str(g[0])); k = r.index(key[s]) + 1 if key[s] in r else None
    if s not in ('S15', 'S17'): R.append(k)
    print(s, key[s], f'shape {g[0]}, {n} keyed uses elsewhere; rank of {key[s]}: {k} of {len(L)}, lift {sc.get(key[s], 0):.2f};', c.most_common(8))
print('undisputed signs: ranks', R, 'mean', round(statistics.mean([x for x in R if x]), 1), 'chance', (len(L) + 1) / 2)
for s, cand in (('S15', 'دخحكزسصغ'), ('S17', 'ثدحنكسشغخ')):
    r, sc, c, n = rank(str(so['98v.10/' + s][0])); print(s, [(l, c[l], round(sc.get(l, 0), 2)) for l in cand])
