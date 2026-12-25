"""Is the table on scan 94 the code of torring1718 and torring1721? Run from this folder: python check_same_code.py
Compares each number and value of the two keys rebuilt from decipherments of the time (Brice Dudout) with the table, with the number
moved by -60 to +60, and with the values of the table shuffled 1,000 times (seed 1707). Spelling is levelled (y=i, v=u, accents, case).
A value agrees when it is equal to one of the values the table gives. Persons (721 and higher in the table) are left out."""
import pathlib, random, re, unicodedata, collections
H = pathlib.Path(__file__).resolve().parent; T = H.parent
def n(s): return re.sub('[^a-z]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()).replace('y', 'i').replace('v', 'u').replace('j', 'i')
def rows(f): return [l.split('\t') for l in f.read_text(encoding='utf-8').splitlines()[1:]]
A = collections.defaultdict(set)
for p in rows(H / 'tables/scan094.tsv'):
    if p[0].isdigit() and int(p[0]) < 721:
        for v in p[1].split(' | '):
            A[int(p[0])] |= {n(v), n(v.split('-')[0])} - {''}
def score(key, table, s): c = [v in table[k + s] for k, v in key.items() if k + s in table]; return sum(c), len(c)
for name in ('torring1721', 'torring1718'):
    key = {int(p[0]): n(p[1]) for p in rows(T / name / 'key.tsv') if p[0].isdigit() and p[2][:1] in 'AB'}
    r = sorted(((score(key, A, s), s) for s in range(-60, 61)), key=lambda x: -x[0][0])
    (hit, of), best = r[0]; rnd = random.Random(1707); ks, vs = list(A), list(A.values()); top = 0
    for _ in range(1000):
        rnd.shuffle(vs); top = max(top, score(key, dict(zip(ks, vs)), best)[0])
    print(f"{name}: best with the number moved by {best:+d}: {hit} of {of} values equal; next best move {r[1][1]:+d}: {r[1][0][0]}; best of 1,000 shuffled tables: {top}")
# Table against table: scan 66 (5 December 1713) with scan 94, names of persons left out as above, and scan 75 with scan 93.
def table(f): return {int(p[0]): {n(v) for v in p[1].split(' | ')} - {''} for p in rows(H / 'tables' / f) if p[0].isdigit()}
for a, b, lim in (('scan066.tsv', 'scan094.tsv', (757, 721)), ('scan075.tsv', 'scan093.tsv', (999, 999))):
    X = {k: v for k, v in table(a).items() if k < lim[0]}; Y = {k: v for k, v in table(b).items() if k < lim[1]}
    f = lambda Y, s: (sum(bool(v & Y[k + s]) for k, v in X.items() if k + s in Y), sum(k + s in Y for k in X))
    r = sorted(((f(Y, s), s) for s in range(-120, 121)), key=lambda x: -x[0][0]); (hit, of), best = r[0]
    rnd = random.Random(1707); ks, vs = list(Y), list(Y.values()); top = 0
    for _ in range(1000):
        rnd.shuffle(vs); top = max(top, f(dict(zip(ks, vs)), best)[0])
    print(f"{a[:7]} against {b[:7]}: best with the number moved by {best:+d}: {hit} of {of} values equal; next best move {r[1][1]:+d}: {r[1][0][0]}; best of 1,000 shuffled tables: {top}")
