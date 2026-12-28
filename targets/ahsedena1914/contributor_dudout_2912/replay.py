"""Recompute the figures of NOTES.md from frozen/ and ../keys/316_1-p081.tsv (standard library only)."""
import pathlib, random
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent
rows = [l.split('\t') for l in (HERE / 'frozen/transcription_barranco1916_p129-130_143.tsv').read_text(encoding='utf-8').splitlines()
        if l and l[0] != '#']
rows = [r for r in rows if len(r) == 3]          # [page.line, number, pencil letter]; the others are clear words
pub = dict(l.split('\t')[:2] for l in (HERE.parent / 'keys/316_1-p081.tsv').read_text(encoding='utf-8').splitlines()[1:])


def table(pages):
    c = defaultdict(Counter)
    for p, n, g in rows:
        if p[:3] in pages and g != '.' and '?' not in n: c[n][g] += 1
    return {n: x.most_common(1)[0][0] for n, x in c.items()}


held = [(n.rstrip('?'), g) for p, n, g in rows if p[:3] == '130' and g != '.']
score = lambda k: sum(k.get(n) == g for n, g in held)
key = table(('129',))
rnd, codes, wit = random.Random(4815317), sorted(key), []
for _ in range(200):
    v = [key[k] for k in codes]; rnd.shuffle(v); wit.append(score(dict(zip(codes, v))))
known = [(n, g) for n, g in held if n in key]
a, w = score(key) / len(held), max(wit) / len(held)
print(f'key of p. 129: {len(key)} numbers')
print(f'declared test, p. 130: {score(key)}/{len(held)} = {a:.4f}; best of 200 witnesses {w:.4f}; {"PASS" if a >= .85 and a >= w + .30 else "FAIL"}')
print(f'on numbers present in the key: {sum(key[n] == g for n, g in known)}/{len(known)}')

full = table(('129', '130'))
got = dict(l.split('\t')[:2] for l in (HERE / 'gloss_table.tsv').read_text(encoding='utf-8').splitlines()[1:])
assert got == full
dif = [(n, 'pencil ' + g, 'key ' + pub[n]) for n, g in sorted(full.items()) if pub[n] != g]
print(f'post hoc, pencil table against ../keys/316_1-p081.tsv: {len(full) - len(dif)}/{len(full)} numbers agree; differ: {dif}')
pos = [(p[:3], int(n.rstrip('?')), g) for p, n, g in rows if g != '.' and p[:3] != '143']
for i in range(4):
    x = [(n, g) for _, n, g in pos if min((n - 1) // 26, 3) == i]
    print(f'  row {i+1}: {sum(pub[f"{n:02d}"] == g for n, g in x)}/{len(x)} glossed positions agree, numbers {sorted({n for n, _ in x})}')
print(f'  all: {sum(pub[f"{n:02d}"] == g for _, n, g in pos)}/{len(pos)}')
print('p. 143, unedited output of the published key:', ''.join(pub[n.rstrip('?')] for p, n, _ in rows if p[:3] == '143'))
