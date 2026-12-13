"""Word-spaced monoalphabetic solver for the Deutschlandsberg card. Standard library + cipherkit.
Three spellings of German are modelled, because a private cipher may write ä ö ü ß as single
signs ("single"), as ae oe ue ss ("folded"), or as bare a o u s ("bare").
solve(words, variant) -> restarts sorted best first; words is a list of lists of symbol names."""
import functools, glob, os, re
from cipherkit.normalize import strip_gutenberg
from cipherkit.lm import CharLM, WordLM
from cipherkit.anneal import anneal, restarts

HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA = {"folded": "abcdefghijklmnopqrstuvwxyz", "bare": "abcdefghijklmnopqrstuvwxyz",
         "single": "abcdefghijklmnopqrstuvwxyzäöüß"}
SUBS = {"folded": {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"},
        "bare": {"ä": "a", "ö": "o", "ü": "u", "ß": "ss"},
        "single": {}}
T0, T1, WW = 2.0, 0.02, 1.0
_M = {}

def spell(text, variant):
    t = text.lower()
    for a, b in SUBS[variant].items():
        t = t.replace(a, b)
    t = re.sub("[^" + ALPHA[variant] + "]+", " ", t)
    return " ".join(t.split())

def models(variant="folded"):
    if variant not in _M:
        raw = "\n".join(strip_gutenberg(open(f, encoding="utf-8").read())
                        for f in sorted(glob.glob(os.path.join(HERE, "corpus", "*.txt"))))
        t = spell(raw, variant)
        _M[variant] = dict(text=t, char=CharLM.from_text(" " + t + " ", order=4), word=WordLM.from_text(t))
    return _M[variant]

def decode(words, m):
    return ["".join(m.get(s, "?") for s in w) for w in words]

def score(words, variant, m):
    M = models(variant)
    dec = decode(words, m)
    return M["char"].score_words(dec) + WW * sum(M["word"].logp_word(w) for w in dec)

def polish(words, variant, m):
    """Greedy: try every reassignment and swap until none improves."""
    m = dict(m); best = score(words, variant, m); syms = sorted(m)
    improved = True
    while improved:
        improved = False
        for s in syms:
            for L in ALPHA[variant]:
                if m[s] == L: continue
                n = dict(m); other = [k for k, v in m.items() if v == L]
                if other: n[other[0]] = m[s]
                n[s] = L
                sc = score(words, variant, n)
                if sc > best + 1e-9: m, best, improved = n, sc, True
    return m, best

def run(words, variant, iters, seed):
    syms = sorted({s for w in words for s in w})
    m, _ = anneal(syms, list(ALPHA[variant]), functools.partial(score, words, variant), bijective=True,
                  iters=iters, t0=T0, t1=T1, seed=seed, swap_prob=0.7)
    return polish(words, variant, m)

def solve(words, variant="folded", seeds=range(16), iters=150000, workers=None):
    return restarts(functools.partial(run, words, variant, iters), list(seeds), workers=workers)
