"""e1_homophone.py -- post hoc to e1: what does the label test (T1, split-free) give on the two real herbals if the
plant's name is a nomenclator entry with h equivalent code words, chosen at random at every occurrence?
The label is one of the h codes; each occurrence of the name in the chapter text is one of the h codes.
Only heading words are recoded (other words cannot produce a hit with a recoded label).  100 draws per h.
usage: python e1_homophone.py   (writes results/e1_homophone.json)
"""
import csv, json, random, pathlib, statistics
_HERE = pathlib.Path(__file__).resolve().parent
D = _HERE / 'data' / 'external' / 'herbal_comparator'
rng = random.Random(1)
def fold(w): return w.replace('v', 'u').replace('j', 'i')
def load(name):
    rows = []
    for r in csv.reader(open(D / name, encoding='utf-8'), delimiter='\t'):
        if len(r) < 3 or not r[0].isdigit(): continue
        rows.append(([fold(w) for w in r[1].split() if w != 'herba' and len(w) >= 2], [fold(w) for w in r[2].split()]))
    return rows
def run(rows, h):
    heads = {w for hd, _ in rows for w in hd}; own = []; oth = []
    for _ in range(100):
        lab = [[(w, rng.randrange(h)) for w in hd] for hd, _ in rows]
        txt = [{(w, rng.randrange(h)) for w in t if w in heads} for _, t in rows]
        n = len(rows); tok = sum(map(len, lab))
        own.append(sum(1 for i in range(n) for x in lab[i] if x in txt[i]) / tok)
        oth.append(sum(1 for i in range(n) for j in range(n) if j != i for x in lab[i] if x in txt[j]) / (n - 1) / tok)
    return {'share_own': round(statistics.mean(own), 4), 'share_own_sd': round(statistics.pstdev(own), 4),
            'share_other': round(statistics.mean(oth), 4), 'excess': round(statistics.mean(own) - statistics.mean(oth), 4)}
out = {}
for nm in ('macer.chapters.tsv', 'pseudo_apuleius.chapters.tsv'):
    rows = load(nm)
    out[nm] = {str(h): run(rows, h) for h in (1, 2, 3, 5, 10, 23, 50)}
out['voynich_reference'] = {'share_own': 0.115, 'share_other': 0.101, 'excess': 0.0144, 'excess_upper95': 0.0274}
(_HERE / 'results' / 'e1_homophone.json').write_text(json.dumps(out, indent=1), encoding='utf-8')
for k, v in out.items(): print(k, json.dumps(v))
