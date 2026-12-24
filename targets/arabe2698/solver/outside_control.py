"""What outside_text.py can and cannot show: the same solver and the same outside texts on passages whose answer is known (247 letters of the clear pages, cut like the message, with 0, 5 and 10 % wrong signs, and with the damage of the message: 11 % wrong signs and 16 letters left out),
and the score of the fixed key of key.tsv under each model beside the best key the solver finds and 2,000 shuffled keys.
   python -X utf8 outside_control.py <folder as in outside_text.py>"""
import sys, random, outside_text as o, domain as d, blind_test as b
from concurrent.futures import ProcessPoolExecutor
N = sum(d.LEN); W = ('Ibn Arabi on letters, passage 1', 'Ibn Arabi on letters, 40 passages', 'Ibn Arabi, five short books on letters', 'Ibn Arabi, random passage 1')
def job(a):
    name, pages, what = a; lp = d.MN.lp if pages is None else d.mix(pages)
    if what == 'key':
        k = {s: v[0] for s, v in o.K.items()}; k['G'] = k.get('B'); me = b.sc(d.S0, k, lp); r = d.solve(d.S0, lp, R=30)[0]
        L = [v[0] for v in o.K.values()]; s = list(o.K); rng = random.Random(1); z = []
        for _ in range(2000): rng.shuffle(L); z.append(b.sc(d.S0, dict(zip(s, L)), lp))
        return name, what, me, r[0], max(z)
    pg, st, p = what; t = list(d.P[pg][st:st+N]); rng = random.Random(pg * 10 + st + (11 if p == 'as' else int(p * 100))); L = sorted(set(t)); t2 = [rng.choice(L) if rng.random() < (.11 if p == 'as' else p) else c for c in t]
    if p == 'as':
        t = list(d.P[pg][st:st+N+16]); keep = sorted(rng.sample(range(N + 16), N)); t = [t[i] for i in keep]; t2 = [rng.choice(L) if rng.random() < .11 else c for c in t]
    r = d.solve(d.cut(t2), lp, R=30)[0]; return name, what, sum(r[2].get(c) == c for c in t) / N, r[0], 0
if __name__ == '__main__':
    T = o.texts(sys.argv[1]); M = [('general model alone', None)] + [(w, T[w]) for w in W]
    J = [(n, p, w) for n, p in M for w in [(g, s, e) for g in (0, 1) for s in (0, 400) for e in (0, .05, .1, 'as')] + ['key']]
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(job, J))
    for n, _ in M:
        v = [r for r in R if r[0] == n]; print(n)
        for e in (0, .05, .1, 'as'): print(f'    known passages, {"damage of the message" if e == "as" else format(e, ".0%") + " wrong signs"}: letters recovered', ' '.join(f'{r[2]:.0%}' for r in v if r[1] != 'key' and r[1][2] == e))
        k = [r for r in v if r[1] == 'key'][0]; print(f'    message: key.tsv scores {k[2]:.2f}; best key found {k[3]:.2f}; best of 2,000 shuffles of key.tsv {k[4]:.2f}')
