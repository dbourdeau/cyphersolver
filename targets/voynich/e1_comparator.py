"""e1_comparator.py -- T1 and T2 of e1 on two real herbals (Macer Floridus; Pseudo-Apuleius), as the positive control.

label = the chapter heading (the plant's name; the word 'herba' dropped), text = the chapter's running text.
T1: heading words found in their own chapter's text against other chapters' text (permutation, one stratum).
T2: the same plant in the other work: heading words of work X found in the matching chapter of work Y against
    Y's other chapters.  Chapters are matched by the first five letters of the folded heading (v->u, j->i).
usage: python e1_comparator.py   (writes results/e1_comparator.json)
"""
import csv, json, random, pathlib, statistics
import e1_labels as E
_HERE = pathlib.Path(__file__).resolve().parent
D = _HERE / 'data' / 'external' / 'herbal_comparator'
rng = random.Random(1)
def fold(w): return w.replace('v', 'u').replace('j', 'i')
def load(name):
    rows = []
    for r in csv.reader(open(D / name, encoding='utf-8'), delimiter='\t'):
        if len(r) < 3 or not r[0].isdigit(): continue
        head = [fold(w) for w in r[1].split() if w != 'herba' and len(w) >= 2]
        rows.append((head, [fold(w) for w in r[2].split()]))
    return rows
def t1(rows, near):
    txt = [set(t) for _, t in rows]; n = len(rows)
    mat = [[E.hits(rows[i][0], txt[j], near) for j in range(n)] for i in range(n)]
    S = sum(mat[i][i] for i in range(n)); sims = []
    for _ in range(2000):
        p = list(range(n)); rng.shuffle(p); sims.append(sum(mat[i][p[i]] for i in range(n)))
    tok = sum(len(h) for h, _ in rows); m = statistics.mean(sims)
    return {'chapters': n, 'label_tokens': tok, 'S': S, 'share_in_own_text': round(S / tok, 3), 'null_mean': round(m, 2),
            'share_in_other_text': round(m / tok, 3), 'R': round(S / m, 2) if m else None, 'p': (sum(s >= S for s in sims) + 1) / 2001}
def t2(X, Y, near):
    key = {h[0][:5]: i for i, (h, _) in enumerate(Y) if h}
    pairs = [(i, key[h[0][:5]]) for i, (h, _) in enumerate(X) if h and h[0][:5] in key]
    txt = [set(t) for _, t in Y]
    obs = sum(E.hits(X[i][0], txt[j], near) for i, j in pairs)
    null = [sum(E.hits(X[i][0], txt[rng.choice([k for k in range(len(Y)) if k != j])], near) for i, j in pairs) for _ in range(2000)]
    return {'pairs': len(pairs), 'observed': obs, 'null_mean': round(statistics.mean(null), 2), 'p': (sum(s >= obs for s in null) + 1) / 2001}
M = load('macer.chapters.tsv'); P = load('pseudo_apuleius.chapters.tsv')
out = {'T1': {'macer_exact': t1(M, False), 'macer_ld1': t1(M, True), 'pseudo_apuleius_exact': t1(P, False), 'pseudo_apuleius_ld1': t1(P, True)},
       'T2': {'macer_heading_in_pseudo_apuleius_exact': t2(M, P, False), 'macer_heading_in_pseudo_apuleius_ld1': t2(M, P, True),
              'pseudo_apuleius_heading_in_macer_exact': t2(P, M, False), 'pseudo_apuleius_heading_in_macer_ld1': t2(P, M, True)}}
(_HERE / 'results' / 'e1_comparator.json').write_text(json.dumps(out, indent=1), encoding='utf-8')
print(json.dumps(out, indent=1))
