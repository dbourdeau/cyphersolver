"""Find a passage whose words fit a run of shortened words (tokens) in order.

A token fits a word when they start with the same letter and the token's letters occur in the word in that order.
Each fit scores -log2(share of corpus words the token fits), so rare fits count most. Tokens and words may be
skipped at a cost (local alignment). Hits are compared with the best score of the same tokens in shuffled order.

    python skeleton_search.py control <corpus.txt ...>       can it find a known passage shortened the same way?
    python skeleton_search.py A|B|lunar|months|characters <corpus.txt ...>
"""
import random, re, sys
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
SKIP_WORD, SKIP_TOKEN, MISS = 1.5, 1.0, -2.0
SECT = {"A": "formula A", "B": "formula B", "lunar": "dreams", "months": "months", "characters": "characters"}


def norm(s):
    s = s.lower().replace("æ", "ae").replace("œ", "oe").replace("ę", "ae")
    s = s.translate(str.maketrans("jvyàáâäéèêëíìîïóòôöúùûü", "iuiaaaaeeeeiiiioooouuuu"))
    return s


def words(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    t = re.sub(r"[-¬]\s*\n\s*", "", t)
    return re.findall(r"[a-z]+", norm(t))


def fits(tok, w):
    if not w or w[0] != tok[0]:
        return False
    it = iter(w)
    return all(c in it for c in tok)


def variants(tok):
    """Letters this hand makes alike: c/e and u/n, one at a time."""
    out = {tok}
    for i, c in enumerate(tok):
        for a, b in ("ce", "ec", "un", "nu"):
            if c == a:
                out.add(tok[:i] + b + tok[i + 1:])
    return out


class Corpus:
    def __init__(self, paths):
        self.w, self.src = [], []
        for p in paths:
            x = words(p)
            self.src.append((len(self.w), p))
            self.w += x
        voc, self.id = np.unique(np.array(self.w), return_inverse=True)
        self.voc = voc.tolist()
        self.cnt = np.bincount(self.id)
        self.by = {}
        for k, v in enumerate(self.voc):
            self.by.setdefault(v[0], []).append(k)
        self.cache = {}

    def row(self, tok):
        if tok not in self.cache:
            m = np.zeros(len(self.voc), bool)
            for v in variants(tok):
                for k in self.by.get(v[0], []):
                    if fits(v, self.voc[k]):
                        m[k] = True
            p = self.cnt[m].sum() / len(self.w)
            s = np.full(len(self.voc), MISS, np.float32)
            if p > 0:
                s[m] = min(-np.log2(p), 14)
            self.cache[tok] = s
        return self.cache[tok][self.id]

    def scan(self, toks, keep=False):
        n = len(self.w)
        H = np.zeros(n, np.float32)
        best = np.zeros(n, np.float32)
        for t in toks:
            d = np.zeros(n, np.float32)
            for k in range(3):                       # up to two extra words between fits
                np.maximum(d[1 + k:], H[:n - 1 - k] - k * SKIP_WORD, out=d[1 + k:])
            H = np.maximum(np.maximum(d + self.row(t), H - SKIP_TOKEN), 0)
            np.maximum(best, H, out=best)
        return best

    def where(self, i):
        s, p = [x for x in self.src if x[0] <= i][-1]
        return re.split(r"[\\/]", p)[-1]

    def top(self, best, k=6):
        out, b = [], best.copy()
        for _ in range(k):
            i = int(b.argmax()); out.append((float(b[i]), i))
            b[max(0, i - 60):i + 60] = 0
        return out


def tokens(name):
    sec, out = None, []
    for line in open(__file__.replace("skeleton_search.py", "reading.txt"), encoding="utf-8"):
        line = line.strip()
        if line.startswith("## "):
            sec = line[3:].split(" (")[0]
        elif line and not line.startswith("#") and sec == SECT[name]:
            for t in line.split(": ", 1)[1].split():
                t = norm(re.split(r"[=~?]", t)[0])
                t = "luna" if t == "l" and name in ("lunar", "characters") else t
                t = re.sub(r"[^a-z]", "", t)
                if t:
                    out.append(t)
    return out


def shorten(w, rng, misread=0.15):
    """First letter always, later consonants mostly, vowels seldom, ending mostly lost: as on the leaf."""
    s = w[0] + "".join(c for c in w[1:] if rng.random() < (0.2 if c in "aeiou" else 0.7))
    if rng.random() < misread:                       # a misread letter
        i = rng.randrange(len(s)); s = s[:i] + rng.choice("ceuntrsi") + s[i + 1:]
    return s


def report(c, toks, shuffles=8):
    best = c.scan(toks)
    rng = random.Random(1); null = []
    for _ in range(shuffles):
        p = toks[:]; rng.shuffle(p); null.append(float(c.scan(p).max()))
    print(f"{len(toks)} tokens, {len(c.w):,} words. Shuffled order, best score: "
          f"{min(null):.0f} to {max(null):.0f} in {shuffles} runs")
    for s, i in c.top(best):
        print(f"  {s:6.1f}  {c.where(i)} word {i}: {' '.join(c.w[max(0, i - 28):i + 4])}")


if __name__ == "__main__":
    mode, paths = sys.argv[1], sys.argv[2:]
    c = Corpus(paths)
    if mode == "control":
        N = 10
        for misread in (0.15, 0.4, 0.6):
            rng = random.Random(7); ok, sc = 0, []
            for _ in range(N):
                i = rng.randrange(1000, len(c.w) - 1000)
                toks = [shorten(w, rng, misread) for w in c.w[i:i + 100]]
                s, j = c.top(c.scan(toks), 1)[0]
                ok += i <= j <= i + 110; sc.append(s)
            print(f"control, {misread:.0%} of tokens with a wrong letter: {ok} of {N} passages of 100 words found again "
                  f"in {len(c.w):,} words, scores {min(sc):.0f} to {max(sc):.0f}")
    else:
        report(c, tokens(mode))
