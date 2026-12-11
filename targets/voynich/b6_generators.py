"""b6_generators.py -- G6 and C6: the b5 candidates plus three declared mechanisms each (b6_PREREG.md).

G6 = DriftCopist + w_prev (copy from the previous page), p_stay (eye stays on the source token), p_lang (language
     habit table).  b5 parameters are frozen; with the three new ones at 0 the output equals b5's G exactly.
C6 = SlotCipher + p_pool (re-emit a recent plaintext word), p_sticky (homophone repeats), ab_rot (rotate slot-weight
     ranks for language B's table).  With p_pool = p_sticky = ab_rot = 0 it is b5's C up to the table cache, which
     re-seeds the generation rng after the (cached) table build.
Neither reads Voynich word types or frequencies.
"""
import os, sys, random, collections, pickle, tempfile
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import a4_selfcitation as a4
import b5_generators as g5
from a4_selfcitation import tok, valid, SIMILAR, FINAL_SUB

G6_DEFAULTS = {'w_prev': 0.0, 'p_stay': 0.0, 'p_lang': 0.0}
C6_DEFAULTS = {'p_pool': 0.0, 'p_sticky': 0.0, 'ab_rot': 0}


class DriftCopist6(g5.DriftCopist):
    def __init__(self, seed=19, **par):
        b5 = {k: v for k, v in par.items() if k in g5.G_DEFAULTS}
        super().__init__(seed, **b5)
        self.seed6 = seed
        self.q = dict(G6_DEFAULTS, **{k: v for k, v in par.items() if k in G6_DEFAULTS})
        self.prev_lines = []; self.last_src = None; self.lang = 'A'; self.lang_habits = {}

    def set_lang(self, lang):
        self.lang = lang
        if lang not in self.lang_habits:
            hr = random.Random(f'lang-{self.seed6}-{lang}')
            self.lang_habits[lang] = {g: hr.choice([v for _, v in tab]) for g, tab in list(SIMILAR.items()) + list(FINAL_SUB.items())}

    def choose_source(self, cur_line, line_initial):
        rng = self.rng; P = self.p; Q = self.q
        if Q['p_stay'] > 0 and self.last_src is not None and rng.random() < Q['p_stay']:
            self.last_source = None                        # lets gen_line copy the same source token again
            return list(self.last_src[0]), list(self.last_src[1])
        pool = None
        if self.page_lines and rng.random() < P['w_page']:
            pool = self.page_lines
        elif Q['w_prev'] > 0 and self.prev_lines and rng.random() < Q['w_prev']:
            pool = self.prev_lines
        if pool is None:
            pool = self.sect_lines[self.sect] if rng.random() < P['w_sect'] and self.sect_lines[self.sect] else self.all_lines
        k = len(pool)
        line = pool[k - 1 - rng.randrange(max(2, k) - 1)] if k > 1 else pool[0]
        p_same = 14 if line_initial else 28
        if rng.randint(1, 100) <= p_same and len(cur_line) < len(line):
            pos = len(cur_line)
        else:
            pos = rng.randrange(len(line))
        g1 = line[pos]
        g2 = line[pos + 1] if pos + 1 < len(line) else (line[pos - 1] if pos > 0 else line[pos])
        self.last_src = (list(g1), list(g2))
        return list(g1), list(g2)

    def replace(self, g, n):
        rng = self.rng
        if self.q['p_lang'] > 0 and rng.random() < self.q['p_lang']:
            tab = self.lang_habits.get(self.lang, {})
            for _ in range(4):
                pos = rng.randrange(len(g)); fav = tab.get(g[pos])
                if fav:
                    cand = g[:pos] + tok(fav) + g[pos + 1:]
                    if cand != g and valid(cand): return cand
        return super().replace(g, n)

    def generate(self, skel, metas):
        init = [tok(w) for w in 'pchal shal shorchdy okeor okain shedy pchedy qotchedy qotar ol lkar'.split()]
        self.all_lines.append(init)
        pages = []
        for pl, (hand, lang, sect) in zip(skel, metas):
            self.set_page(hand, lang, sect); self.set_lang(lang)
            self.prev_lines = self.page_lines
            self.page_lines = []; self.page_counts = collections.Counter(); self.last_src = None
            lines = []
            for (n, clen, ps) in pl:
                ln = self.gen_line(max(clen, 8), ps)
                self.page_lines.append(ln); self.all_lines.append(ln); self.sect_lines[self.sect].append(ln)
                lines.append({'words': [''.join(g) for g in ln], 'para_start': ps})
            pages.append({'folio': '', 'lang': lang, 'lines': lines})
        return pages


def wsample_rot(rng, seq, rot):
    n = len(seq)
    return rng.choices(seq, [0.6 ** ((i + rot) % n) for i in range(n)])[0]


_TABLES = {}
_CACHE_DIR = os.environ.get('B6_CACHE', os.path.join(tempfile.gettempdir(), 'b6cache'))


class SlotCipher6(g5.SlotCipher):
    """b5 SlotCipher with the table build split out (cached) and the three C6 mechanisms."""
    def __init__(self, seed=19, **par):
        b5 = {k: v for k, v in par.items() if k in g5.C_DEFAULTS}
        self.q = dict(C6_DEFAULTS, **{k: v for k, v in par.items() if k in C6_DEFAULTS})
        self.q['ab_rot'] = int(round(self.q['ab_rot']))
        p = dict(g5.C_DEFAULTS, **b5)
        key = (seed, round(p['nomen']), round(p['homo']), round(p['overlap'], 6), self.q['ab_rot'])
        tab = _TABLES.get(key)
        path = os.path.join(_CACHE_DIR, 'tab_%s.pkl' % '_'.join(str(x) for x in key))
        if tab is None and os.path.exists(path):
            tab = pickle.load(open(path, 'rb'))
        if tab is None:
            tab = self._build(seed, p, self.q['ab_rot'])
            os.makedirs(_CACHE_DIR, exist_ok=True); pickle.dump(tab, open(path, 'wb'))
        _TABLES[key] = tab
        self.rng = random.Random(seed * 7 + 1); self.p = p
        self.streams, self.bigrams, self.nomen, self.table = tab
        self.cursor = collections.Counter(); self.recent = collections.defaultdict(lambda: collections.deque(maxlen=200))
        self.last_h = {}

    @staticmethod
    def _build(seed, p, rot):
        rng = random.Random(seed)
        streams = {k: [w for b in v for w in g5.pliny_words(b)] for k, v in g5.STREAMS.items()}
        allw = [w for v in streams.values() for w in v]
        bg = collections.Counter(a + b for w in allw for a, b in zip(w, w[1:]))
        bigrams = {b for b, _ in bg.most_common(60)}
        nomen = {w for w, _ in collections.Counter(allw).most_common(int(round(p['nomen'])))}
        units = sorted(set('abcdefghiklmnopqrstuvxyz') | bigrams) + sorted(nomen)
        used = set(); table = {'A': {}, 'B': {}}
        def fresh(longer, r):
            for _ in range(500):
                g = [x for x in (wsample_rot(rng, g5.PREFIX, r), wsample_rot(rng, g5.CORE, r), wsample_rot(rng, g5.SUFFIX, r)) if x]
                if longer: g = [x for x in (wsample_rot(rng, g5.PREFIX, r), wsample_rot(rng, g5.CORE, r)) if x] + g
                g = [h for x in g for h in tok(x)]
                s = ''.join(g)
                if valid(g) and s not in used:
                    used.add(s); return s
            return s
        h = max(1, int(round(p['homo'])))
        for u in units:
            nom = len(u) > 2
            a = [fresh(nom, 0) for _ in range(h)]
            table['A'][u] = a
            table['B'][u] = a if rng.random() < p['overlap'] else [fresh(nom, rot) for _ in range(h)]
        return streams, bigrams, nomen, table

    def parse(self, w):
        rng = self.rng
        if w in self.nomen:
            return [w]
        out = []; i = 0
        while i < len(w):
            if i + 1 < len(w) and w[i:i + 2] in self.bigrams and rng.random() >= self.p['p_single']:
                out.append(w[i:i + 2]); i += 2
            else:
                out.append(w[i]); i += 1
        return out

    def units(self, stream):
        ws = self.streams[stream]; rng = self.rng; Q = self.q
        while True:
            rec = self.recent[stream]
            if Q['p_pool'] > 0 and len(rec) > 20 and rng.random() < Q['p_pool']:
                w = rec[len(rec) - 1 - min(len(rec) - 1, int(rng.expovariate(1 / 40.0)))]
            else:
                w = ws[self.cursor[stream] % len(ws)]; self.cursor[stream] += 1
            rec.append(w)
            for u in self.parse(w):
                yield u

    def token(self, unit, lang):
        rng = self.rng
        if rng.random() < self.p['p_null']:
            return rng.choice(rng.choice(list(self.table[lang].values())))
        key = (lang, unit)
        if self.q['p_sticky'] > 0 and key in self.last_h and rng.random() < self.q['p_sticky']:
            return self.last_h[key]
        t = rng.choice(self.table[lang][unit]); self.last_h[key] = t
        return t


def make_G6(seed, **par):
    real = g5.real_pages()
    return DriftCopist6(seed, **par).generate(a4.skeleton(real), [(p['hand'], p['lang'], p['sect']) for p in real])


def make_C6(seed, **par):
    real = g5.real_pages()
    return SlotCipher6(seed, **par).generate(a4.skeleton(real), [(p['hand'], p['lang'], p['sect']) for p in real])
