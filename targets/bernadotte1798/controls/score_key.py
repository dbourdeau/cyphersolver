"""score_key.py KEY.json CIPHER.txt CORPUS.txt [ncontrols]
KEY.json: {"123": "text", ...}. Empty string = null. Groups with ? are excluded.
Score: mean log-prob per letter (character trigrams, letters only) over runs of consecutive covered groups.
Controls: the key's values are permuted among the key's numbers (seeded), nothing else changes."""
import sys, json, re, random, math, unicodedata
from collections import Counter

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if c.isascii() and c.isalpha())
    return s.replace("j", "i").replace("v", "u")

def groups(path):
    out = []
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or ":" not in line: continue
        for t in line.split(":", 1)[1].split():
            out.append(int(t) if t.isdigit() else None)
    return out

class LM:
    def __init__(self, path):
        t = norm(open(path, encoding="utf-8", errors="ignore").read())
        self.c3 = Counter(t[i:i+3] for i in range(len(t)-2))
        self.c2 = Counter(t[i:i+2] for i in range(len(t)-2))
    def lp(self, s):
        return sum(math.log((self.c3[s[i:i+3]] + 0.05) / (self.c2[s[i:i+2]] + 1.3)) for i in range(len(s)-2)), max(0, len(s)-2)

def score(key, gs, lm):
    tot = n = 0; run = ""
    for g in gs + [None]:
        if g is not None and g in key: run += key[g]; continue
        if len(run) > 2:
            a, b = lm.lp(run); tot += a; n += b
        run = ""
    return tot / n if n else float("-inf")

if __name__ == "__main__":
    key = {int(k): norm(v) for k, v in json.load(open(sys.argv[1], encoding="utf-8")).items()}
    gs = groups(sys.argv[2]); lm = LM(sys.argv[3]); N = int(sys.argv[4]) if len(sys.argv) > 4 else 2000
    read = [g for g in gs if g is not None]
    cov = sum(g in key for g in read)
    real = score(key, gs, lm)
    rng = random.Random(1798); ks = sorted(key); ctr = []
    for _ in range(N):
        vs = [key[k] for k in ks]; rng.shuffle(vs)
        ctr.append(score(dict(zip(ks, vs)), gs, lm))
    m = sum(ctr) / N; sd = (sum((x-m)**2 for x in ctr) / N) ** .5
    print(json.dumps({"groups_read": len(read), "covered": cov, "coverage": round(cov/len(read), 3),
        "score": round(real, 4), "control_mean": round(m, 4), "control_max": round(max(ctr), 4),
        "z": round((real-m)/sd, 2), "controls_ge": sum(x >= real for x in ctr), "n": N}, indent=1))
    print(" ".join(key.get(g, "[%s]" % g) if g is not None else "???" for g in gs))
