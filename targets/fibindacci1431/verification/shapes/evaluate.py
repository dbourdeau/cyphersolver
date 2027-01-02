"""Join the two blind shape readings back to their places (PLAN.md, rules 1 and 3) and print the tallies.
usage (from this folder): python -I evaluate.py      writes SHAPES.tsv (first batch) and SHAPES2.tsv (second batch)"""
import json, collections, pathlib
H = pathlib.Path(__file__).resolve().parent
inv = {v: k for k, v in json.loads((H / 'plate_codes.json').read_text()).items()}
def load(order, answers):
    A = {}
    for w in 'XY':
        o = json.loads((H / order.format(w)).read_text())
        for l in (H / answers.format(w)).read_text(encoding='utf-8').splitlines():
            r = (l.split('\t') + [''] * 5)[:5]
            if not r[0].strip().isdigit(): continue
            others = [inv[x.strip()] for x in r[2].replace(';', ',').split(',') if x.strip() in inv]
            A.setdefault(tuple(o[int(r[0]) - 1]), {})[w] = (inv.get(r[1].strip(), r[1].strip()), others, r[3].strip())
    return A
A = load('order_{}.json', 'ANSWERS_{}.tsv'); T = collections.defaultdict(collections.Counter); either = 0
out = ['group\tplace\tx\tbest_X\tothers_X\tbest_Y\tothers_Y\timage']
for it in sorted(A, key=lambda i: (i[0], i[1], i[3])):
    X, Y = A[it]['X'], A[it]['Y']; T[it[0]][(X[0], Y[0])] += 1
    if it[0] == 'S': either += all('8' == r[0] or '8' in r[1] for r in (X, Y))
    im = X[0] if X[0] == Y[0] and X[0] != 'NONE' else 'OPEN'
    out.append('\t'.join([it[0], it[1], str(it[3]), X[0], ','.join(X[1]), Y[0], ','.join(Y[1]), im]))
(H / 'SHAPES.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
for g in sorted(T): print(g, sum(T[g].values()), {f'{a}|{b}': n for (a, b), n in T[g].most_common()})
print('open S: 8 best or allowed by both readers in', either, 'of', sum(T['S'].values()))
B = load('order2_{}.json', 'ANSWERS_{}2.tsv')
out = ['place\tx\tbest_X\tothers_X\tcancelled_X\tbest_Y\tothers_Y\tcancelled_Y']
for it in sorted(B, key=lambda i: (i[1], i[3])):
    X, Y = B[it]['X'], B[it]['Y']; out.append('\t'.join([it[1], str(it[3]), X[0], ','.join(X[1]), X[2], Y[0], ','.join(Y[1]), Y[2]]))
(H / 'SHAPES2.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8'); print('second batch:', len(B), 'signs')
