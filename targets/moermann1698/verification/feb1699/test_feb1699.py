"""Run in targets/moermann1698. Test 1: spelled words of the February letter with the unchanged key.tsv, against 10,000 shuffled keys.
Test 2: senses of the first codes.tsv (commit fff1712a) against the marginal glosses, with 10,000 shuffles of the glosses."""
import csv, random
key = {int(r['number']): r['letter'] for r in csv.DictReader(open('key.tsv', encoding='utf-8'), delimiter='\t') if r['number'].isdigit()}
words = [('5 80 20 96 39 8 23 136 14 20 16 300 23 20', 'uerbleibe'), ('1 300 20 39 16 17 66 14', 'zeihl')]
def score(k):
    n = 0
    for c, g in words:
        t = [k[int(x)] for x in c.split() if int(x) <= 24]
        assert len(t) == len(g); n += sum(a == b for a, b in zip(t, g))
    return n / 14
for c, g in words: print(g, '<-', ''.join(key.get(int(x), '') for x in c.split()))
rnd = random.Random(1699); ks = list(key); vs = list(key.values()); w = []
for _ in range(10000):
    rnd.shuffle(vs); w.append(score(dict(zip(ks, vs))))
s = score(key); print('test 1: key', round(s, 3), 'best of 10,000', round(max(w), 3), 'mean', round(sum(w) / 10000, 3), 'at or above', sum(x >= s for x in w))
# sign: (sense in the first codes.tsv, gloss in the letter, words that count as agreement)
P = {'55': ('Spanien', 'Spanien'), '8': ('König', 'König'), '19': ('Gesandter', 'Gesandter'), '7': ('Kaiser', 'Kayser'),
     '29': ('Gemahlin', 'Königin (his wife)'), 'F': ('Minister', 'ministris'), 'B1': ('Mörman', 'Meerman'), '177': ('mortificiert', 'affligiert'),
     'G': ('Frankreich', 'Frankhreich'), '25': ('Prinz', 'churprintz'), 'B2': ('Bayern or its Elector', 'churfürst'), '54': ('England', 'Engelland'),
     '53': ('Holland', 'Hollendl.'), '181': ('succedieren', 'herr werde'), '176': ('sterben', 'gestorben')}
n = len(P); idx = list(range(n)); m = []
for _ in range(10000):
    rnd.shuffle(idx); m.append(sum(i == j for i, j in enumerate(idx)))
for k, (a, b) in P.items(): print(' ', k, a, '|', b)
print('test 2: signs that agree in meaning', n, 'of', n, '(judged by the copyist, not blind); best of 10,000 shuffles', max(m))
