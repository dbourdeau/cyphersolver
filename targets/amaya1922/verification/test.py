"""Tests of PROTOCOL.md. python3 -I test.py"""
import pathlib, random, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
R = next(p for p in H.parents if (p / 'targets' / 'servin1923').is_dir())
def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ñ', '\x01'))
    return ''.join(c for c in s if c.isalpha() or c == '\x01').replace('\x01', 'ñ')
num = lambda s: str(int(s)) if s.isdigit() else s
T = {}
src = (R / 'research/hunt_2026-12-23/mexico5/felicista_keys.py').read_text(encoding='utf-8')
for name, key in (('Amaya', 'Amaya-Lozano 1921'), ('Corona', 'Corona 1922'), ('Berber', 'Berber 1921')):
    body = re.search(r"q\('" + re.escape(key) + r"','([^']*)'", src)[1]
    T[name] = {num(k): v for v, k in (x.split('=') for x in body.split())}
g = re.search(r"grid\('Charles March 1922',\[(.*?)\]\)", src)[1]
T['Charles'] = {t + u: c for tens, units, let in re.findall(r"\('(\d+)','(\d+)','(\w+)'\)", g) for u, c in zip(units, let) for t in tens}
def tsv(p, s, v):
    d = {}
    for l in (R / p).read_text(encoding='utf-8').splitlines():
        q = l.split('\t')
        if l[:1] == '#' or q[0] == 'code' or len(q) <= v or q[v] == '·': continue
        d[num(q[s])] = norm(q[v])
    return d
T['Carlos'] = tsv('targets/carlos1924/key.tsv', 0, 1)
T['Seavell'] = {}
for l in (R / 'targets/seavell1923/key.tsv').read_text(encoding='utf-8').splitlines():
    if l[0] != '#': q = l.split('\t'); T['Seavell'][num(q[1])] = q[2]
T['Bajio'] = tsv('targets/felicista1922/key.tsv', 0, 1)
T['ClaveE'] = tsv('targets/servin1923/key.tsv', 1, 2)
rows = [l.split('\t') for l in (H / 'runs.tsv').read_text(encoding='utf-8').splitlines() if l[0] != '#']
letters = list(dict.fromkeys(r[0] for r in rows))
use = {d: [(r[3].split('-'), norm(re.sub(r'\bGral\b', 'general', r[4]))) for r in rows if r[0] == d and r[5] == 'T'] for d in letters}
dec = lambda k, s: ''.join(norm(x) if x.isalpha() and x.islower() else k.get(num(x), '·') for x in s)
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1): c.append(min(p[j] + 1, c[-1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1]
def score(k, runs): return 1 - sum(lev(dec(k, s), w) for s, w in runs) / sum(len(w) for _, w in runs)
want = {'3.322.1': 'Amaya', '5.529.2': 'Amaya', '6.559.1': 'Amaya', '4.406.1': 'Charles', '4.424.2': 'ClaveE', '6.537.2': 'Seavell', '6.563.2': 'Seavell'}
def control(k, runs, rng):
    a, v, best = list(k), list(k.values()), -9
    for _ in range(1000): rng.shuffle(v); best = max(best, score(dict(zip(a, v)), runs))
    return best
if __name__ == '__main__':
    print('Every table on every glossed letter')
    print('letter\t' + '\t'.join(T))
    for d in letters:
        if use[d]: print(d + '\t' + '\t'.join(f'{score(k, use[d]):.3f}' for k in T.values()))
    print('\nExpected table against 1000 permuted copies')
    rng = random.Random(12919)
    for d, t in want.items():
        s, b = score(T[t], use[d]), control(T[t], use[d], rng)
        print(f'{d}\t{t}\t{sum(len(w) for _, w in use[d])} letters\t{s:.3f}\tbest permuted {b:.3f}\t{"PASS" if s >= .85 and s >= b + .3 else "NOT PASSED"}')
    for n, ds in (('Amaya, three letters', ('3.322.1', '5.529.2', '6.559.1')), ('Corona, two letters', ('6.537.2', '6.563.2'))):
        rr = [x for d in ds for x in use[d]]; k = T[want[ds[0]]]
        s, b = score(k, rr), control(k, rr, rng); print(f'{n}\t{want[ds[0]]}\t{sum(len(w) for _, w in rr)} letters\t{s:.3f}\tbest permuted {b:.3f}\t{"PASS" if s >= .85 and s >= b + .3 else "NOT PASSED"}')
    print('\nOutput of the expected table, run by run')
    for r in rows:
        if r[0] in want: print(f"{r[0]} {r[1]}\t{'|'.join(dec(T[want[r[0]]], [x]) for x in r[3].split('-'))}\tgloss: {r[4]}")
    print('\n4.347.1, 92-98-97 in every table')
    for t, k in T.items(): print(f"{t}\t{'|'.join(k.get(x, '·') for x in ('92', '98', '97'))}")
    print('\nOne letter left out, table from the other letters of the writer')
    for ds in (('3.322.1', '5.529.2', '6.559.1'), ('6.537.2', '6.563.2')):
        for d in ds:
            k = {}
            for o in ds:
                if o != d:
                    for s, w in use[o]:
                        if len(s) == len(w):
                            for a, c in zip(s, w): k.setdefault(num(a), []).append(c)
            k = {a: max(sorted(set(v)), key=v.count) for a, v in k.items()}
            pr = [(num(a), c) for s, w in use[d] if len(s) == len(w) for a, c in zip(s, w)]
            hit = [(a, c) for a, c in pr if a in k]
            print(f'{d}\t{len(pr)} signs in runs of equal length, {len(hit)} have a value, {sum(k[a] == c for a, c in hit)} agree; wrong: {[(a, k[a], c) for a, c in hit if k[a] != c]}')
