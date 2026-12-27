"""Italian letter model, 16th-century spelling: v->u, j->i, no accents, 20 letters.
Needs guicciardini.txt (python get_guicciardini.py) and april_readable.md, a copy of
targets/birago1571/lasry/report/readable.md (George Lasry). Writes italian_4gram.npy, italian_letters.npy, holdout.txt."""
import re, unicodedata, numpy as np
from pathlib import Path
AL = "abcdefghilmnopqrstuz"; IX = {c: i for i, c in enumerate(AL)}; K = len(AL)
def clean(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("v", "u").replace("j", "i").replace("y", "i").replace("k", "c").replace("w", "u").replace("x", "s")
    return re.sub("[^a-z]", "", s)
HERE = Path(__file__).parent
def build(path=HERE / "italian_4gram.npy"):
    g = clean((HERE / "guicciardini.txt").read_text()); (HERE / "holdout.txt").write_text(g[-20000:]); g = g[:-20000]
    b = clean(re.sub(r"[#*\[\]?]", " ", (HERE / "april_readable.md").read_text()))
    txt = [(g, 1.0), (b, 8.0)]           # Birago's own prose weighted up
    c = [np.full([K]*n, 0.0) for n in (1, 2, 3, 4)]
    for t, w in txt:
        a = np.array([IX[ch] for ch in t if ch in IX])
        np.add.at(c[0], (a,), w); np.add.at(c[1], (a[:-1], a[1:]), w)
        np.add.at(c[2], (a[:-2], a[1:-1], a[2:]), w); np.add.at(c[3], (a[:-3], a[1:-2], a[2:-1], a[3:]), w)
    p1 = c[0] / c[0].sum()
    p2 = (c[1] + 0.5 * p1[None, :]) / (c[1].sum(-1, keepdims=True) + 0.5)
    p3 = (c[2] + 1.0 * p2[None, :, :]) / (c[2].sum(-1, keepdims=True) + 1.0)
    p4 = (c[3] + 2.0 * p3[None, :, :, :]) / (c[3].sum(-1, keepdims=True) + 2.0)
    np.save(path, np.log(p4).astype(np.float32)); np.save(HERE / "italian_letters.npy", p1)
    print("letters", len(g), len(b), " unigram:", " ".join(f"{ch}{p1[i]*100:.1f}" for i, ch in enumerate(AL)))
    # per-letter score of held-in sample, for reference
    a = np.array([IX[ch] for ch in b]); L = np.log(p4)
    print("Birago text avg 4-gram logp/letter: %.3f" % L[a[:-3], a[1:-2], a[2:-1], a[3:]].mean())
if __name__ == "__main__": build()
