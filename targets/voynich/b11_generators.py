"""b11_generators.py -- R11 "rule and reuse": one sheet of three columns and five habits, no plaintext, no table.  b11_PREREG.md."""
import os, sys, math, random
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b5_generators as g5, b6_generators as g6, b7_generators as g7
from b7_generators import tok, valid

GAL = set('ktpf'); COLS = (g5.PREFIX, g5.CORE, g5.PREFIX, g5.CORE, g5.SUFFIX)   # a short word uses the last three
R11_DEFAULTS = {'p_reuse': 0.3, 'tau': 30.0, 'p_mod': 0.5, 'p_long': 0.2, 'ab_rot': 0, 'kappa': 1.0, 'gamma': 0.3}
_r = random.Random(4109); _al = 'abcdefghijklmnopqrstuvwxyz'
PREF = {a: {b: _r.gauss(0, 1) for b in _al} for a in _al}                      # b10's table


def ok(t):
    return bool(''.join(t)) and valid([h for x in t if x for h in tok(x)])


class RuleReuse:
    def __init__(self, seed=19, **par):
        self.rng = random.Random(seed); self.p = dict(R11_DEFAULTS, **par)
        self.rot = int(round(self.p['ab_rot'])); self.hist = {'A': [], 'B': []}

    def fresh(self, rot):
        rng = self.rng; long = rng.random() < self.p['p_long']
        for _ in range(500):
            t = tuple((g6.wsample_rot(rng, c, rot) if (long or i >= 2) else '') for i, c in enumerate(COLS))
            if ok(t): return t
        return t

    def candidate(self, lg):
        rng = self.rng; p = self.p; h = self.hist[lg]; rot = self.rot if lg == 'B' else 0
        if h and rng.random() < p['p_reuse']:
            back = int(rng.expovariate(1.0 / max(p['tau'], 1e-6)))
            if back < len(h):
                t = h[len(h) - 1 - back]
                if rng.random() < p['p_mod']:
                    slots = [i for i in range(5) if i >= 2 or t[0] or t[1]]
                    for _ in range(20):
                        i = rng.choice(slots); c = list(t); c[i] = g6.wsample_rot(rng, COLS[i], rot); c = tuple(c)
                        if c != t and ok(c): return c
                return t
        return self.fresh(rot)

    def token(self, lg, prev, first):
        rng = self.rng; c = [self.candidate(lg) for _ in range(6)]; s = [''.join(t) for t in c]
        if first:
            g = [i for i in range(6) if s[i][0] in GAL]
            i = rng.choice(g) if g and rng.random() < self.p['gamma'] else rng.randrange(6)
        elif prev and self.p['kappa'] > 0:
            row = PREF[prev[-1]]; i = rng.choices(range(6), [math.exp(self.p['kappa'] * row[x[0]]) for x in s])[0]
        else:
            i = rng.randrange(6)
        self.hist[lg].append(c[i]); return s[i]

    def generate(self, skel, metas):
        pages = []
        for pl, (hand, lang, sect) in zip(skel, metas):
            lg = 'B' if lang == 'B' else 'A'; lines = []
            for (n, _, ps) in pl:
                ws = []
                for i in range(n): ws.append(self.token(lg, ws[-1] if ws else None, i == 0))
                lines.append({'words': ws, 'para_start': ps})
            pages.append({'folio': '', 'lang': lang, 'lines': lines})
        return pages


def make_R11(seed, **par):
    skel, metas = g7._real(); return RuleReuse(seed, **par).generate(skel, metas)
