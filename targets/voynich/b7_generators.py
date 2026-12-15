"""b7_generators.py -- T7 (table and reuse, no plaintext) and C7 (b6's C6 plus a page topic pool).  b7_PREREG.md.

Neither reads Voynich word types or frequencies.
"""
import os, sys, random, bisect, itertools
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import a4_selfcitation as a4
import b5_generators as g5
import b6_generators as g6
from a4_selfcitation import valid
import functools
tok = functools.lru_cache(maxsize=None)(lambda x: tuple(a4.tok(x)))   # same output as a4.tok, cached: the table build calls it millions of times
g6.tok = tok

T7_DEFAULTS = {'n_types': 2000, 'zipf': 1.0, 'p_reuse': 0.3, 'tau': 30.0, 'p_mod': 0.5, 'overlap': 0.7, 'ab_rot': 0}
SLOTS = (g5.PREFIX, g5.CORE, g5.SUFFIX)


class TableReuse:
    def __init__(self, seed=19, **par):
        self.rng = rng = random.Random(seed); self.p = p = dict(T7_DEFAULTS, **par)
        n = max(20, int(round(p['n_types']))); self.rot = int(round(p['ab_rot']))
        used = set()
        def fresh(rot):
            for _ in range(500):
                t = tuple(g6.wsample_rot(rng, s, rot) for s in SLOTS)
                s = ''.join(t)
                if s and s not in used and valid([h for x in t if x for h in tok(x)]):
                    used.add(s); return t
            return t
        A = [fresh(0) for _ in range(n)]
        B = [w if rng.random() < p['overlap'] else fresh(self.rot) for w in A]
        self.table = {'A': A, 'B': B}
        self.cum = list(itertools.accumulate((r + 1) ** (-p['zipf']) for r in range(n)))
        self.hist = {'A': [], 'B': []}

    def draw(self, lg):
        return self.table[lg][bisect.bisect_left(self.cum, self.rng.random() * self.cum[-1])]

    def token(self, lg):
        rng = self.rng; p = self.p; h = self.hist[lg]
        if h and rng.random() < p['p_reuse']:
            back = int(rng.expovariate(1.0 / max(p['tau'], 1e-6)))
            if back < len(h):
                t = h[len(h) - 1 - back]
                if rng.random() < p['p_mod']:
                    rot = self.rot if lg == 'B' else 0
                    for _ in range(20):
                        i = rng.randrange(3); c = list(t); c[i] = g6.wsample_rot(rng, SLOTS[i], rot); c = tuple(c)
                        if c != t and ''.join(c) and valid([g for x in c if x for g in tok(x)]):
                            t = c; break
                h.append(t); return t
        t = self.draw(lg); h.append(t); return t

    def generate(self, skel, metas):
        pages = []
        for pl, (hand, lang, sect) in zip(skel, metas):
            lg = 'B' if lang == 'B' else 'A'
            lines = [{'words': [''.join(self.token(lg)) for _ in range(n)], 'para_start': ps} for (n, _, ps) in pl]
            pages.append({'folio': '', 'lang': lang, 'lines': lines})
        return pages


class SlotCipher7(g6.SlotCipher6):
    def __init__(self, seed=19, **par):
        self.p_jump = par.pop('p_jump', 0.0)
        super().__init__(seed, **par)
        # a jump can land on words the sequential read of b5/b6 never reached (letters w, j outside the unit table):
        # drop them.  Deviation from b7_PREREG.md, recorded in NOTES.md; with p_jump = 0 the output is still C6's.
        ok = set('abcdefghiklmnopqrstuvxyz')
        self.streams = {k: [w for w in v if set(w) <= ok] for k, v in self.streams.items()}

    def generate(self, skel, metas):
        gens = {}; pages = []
        for pl, (hand, lang, sect) in zip(skel, metas):
            lg = 'B' if lang == 'B' else 'A'
            st = g5.SECTION_BOOKS.get(sect, 'herb')
            if self.p_jump > 0 and self.rng.random() < self.p_jump:
                self.cursor[st] = self.rng.randrange(len(self.streams[st]))
            g = gens.setdefault(st, self.units(st))
            lines = [{'words': [self.token(next(g), lg) for _ in range(n)], 'para_start': ps} for (n, _, ps) in pl]
            pages.append({'folio': '', 'lang': lang, 'lines': lines})
        return pages


def _real():
    real = g5.real_pages()
    return a4.skeleton(real), [(p['hand'], p['lang'], p['sect']) for p in real]


def make_T7(seed, **par):
    skel, metas = _real(); return TableReuse(seed, **par).generate(skel, metas)


def make_C7(seed, **par):
    skel, metas = _real(); return SlotCipher7(seed, **par).generate(skel, metas)
