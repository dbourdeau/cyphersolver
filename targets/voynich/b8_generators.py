"""b8_generators.py -- C7's machinery and frozen parameters with a plaintext that means nothing.  b8_PREREG.md.
S1: Pliny's words, shuffled within each stream.  S2: invented words (Simon process over letter-trigram words).
"""
import os, sys, random, collections
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import a4_selfcitation as a4
import b5_generators as g5
import b6_generators as g6
import b7_generators as g7

OK = set('abcdefghiklmnopqrstuvxyz')
_PLINY = {}


def pliny_streams():
    if not _PLINY:
        for k, v in g5.STREAMS.items():
            _PLINY[k] = [w for b in v for w in g5.pliny_words(b) if set(w) <= OK]
    return _PLINY


class Shuffled7(g7.SlotCipher7):
    """S1: C7 with each stream's words shuffled once."""
    def __init__(self, seed=19, **par):
        super().__init__(seed, **par)
        r = random.Random(seed * 13 + 5)
        st = {}
        for k in sorted(self.streams):
            v = list(self.streams[k]); r.shuffle(v); st[k] = v
        self.streams = st


def invented_streams(seed):
    """S2 source: per stream, a Simon process of invented words; same length and types/tokens as the Pliny stream."""
    P = pliny_streams(); r = random.Random(seed * 31 + 8)
    tri = collections.defaultdict(collections.Counter)
    for v in P.values():
        for w in v:
            s = '^^' + w + '$'
            for i in range(len(s) - 2): tri[s[i:i + 2]][s[i + 2]] += 1
    tri = {k: (list(c), list(c.values())) for k, c in tri.items()}
    def word():
        while True:
            s = '^^'
            while True:
                a, wts = tri[s[-2:]]; c = r.choices(a, wts)[0]
                if c == '$' or len(s) > 20: break
                s += c
            if 1 <= len(s) - 2 <= 15: return s[2:]
    out = {}
    for k in sorted(P):
        n = len(P[k]); alpha = len(set(P[k])) / n; seen = set(); seq = []
        while len(seq) < n:
            if not seq or r.random() < alpha:
                for _ in range(200):
                    w = word()
                    if w not in seen: break
                seen.add(w); seq.append(w)
            else:
                seq.append(seq[r.randrange(len(seq))])
        out[k] = seq
    return out


class Invented7(g7.SlotCipher7):
    """S2: the whole cipher (bigrams, nomenclator, table) built from invented streams with C7's parameters."""
    _SRC = None

    def __init__(self, seed=19, **par):
        Invented7._SRC = invented_streams(seed)
        keep = (g6._TABLES, g6._CACHE_DIR, g5.pliny_words, g5.STREAMS)
        try:
            g6._TABLES = {}; g6._CACHE_DIR = os.path.join(keep[1], 'b8_S2')
            g5.STREAMS = {k: [k] for k in Invented7._SRC}          # one pseudo-book per stream
            g5.pliny_words = lambda b: Invented7._SRC[b]
            super().__init__(seed, **par)
        finally:
            g6._TABLES, g6._CACHE_DIR, g5.pliny_words, g5.STREAMS = keep


def make_S1(seed, **par):
    skel, metas = g7._real(); return Shuffled7(seed, **par).generate(skel, metas)


def make_S2(seed, **par):
    skel, metas = g7._real(); return Invented7(seed, **par).generate(skel, metas)
