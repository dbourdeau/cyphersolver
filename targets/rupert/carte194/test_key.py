#!/usr/bin/env python3
"""Fixed-key test of the Carte 194 table. Usage: python test_key.py WARBURTON2_TXT WARBURTON3_TXT
The two files are the archive.org OCR texts memoirsofprincer02warbuoft and memoirsofprincer03warbuoft.
Rule and thresholds are in PROTOCOL.md. No value is fitted here."""
import json, math, pathlib, random, re, sys
from collections import Counter
HERE = pathlib.Path(__file__).resolve().parent
N = 1000
SEED = 1944
CONTROLS = ["carte1645", "hmc1644", "charles1644", "digby1644"]
PRIMARY = ["trevor1645", "maurice1645", "digby1645_4703", "digby1645_4704", "r931"]
SECONDARY = ["f9_1646", "f10_1646", "f104_1646"]
def fold(s):
    return re.sub("[^a-z]", "", s.lower().replace("j", "i").replace("v", "u"))
def load_key():
    k = {}
    for line in (HERE / "key_carte194.tsv").read_text(encoding="utf-8").splitlines()[4:]:
        g, kind, v = line.split("\t")
        k[g] = (kind, fold(v) if kind == "letter" else v)
    return k
def tokens(name):
    body = "\n".join(l for l in (HERE / "texts" / (name + ".txt")).read_text(encoding="utf-8").splitlines() if not l.startswith("#"))
    return re.findall(r"\[[^\]]*\]|\S+", body)
def runs(toks, key):
    """Maximal runs of letter groups. Nulls are skipped. Any other group or a clear word ends a run."""
    out, cur = [], []
    for t in toks:
        kind = key.get(t, ("",))[0]
        if kind == "letter": cur.append(t)
        elif kind == "null": continue
        else:
            if cur: out.append(cur)
            cur = []
    if cur: out.append(cur)
    return out
def model(train):
    A = "abcdefghiklmnopqrstuwxyz"
    c3, c2 = Counter(), Counter()
    for i in range(len(train) - 2):
        c3[train[i:i + 3]] += 1; c2[train[i:i + 2]] += 1
    c1 = Counter(train); n = len(train); b2 = Counter(train[i:i + 2] for i in range(n - 1))
    p1 = {a: math.log((c1[a] + 1) / (n + 24)) for a in A}
    p2 = {a + b: math.log((b2[a + b] + .5) / (c1[a] + 12)) for a in A for b in A}
    p3 = {a + b + c: math.log((c3[a + b + c] + .5) / (c2[a + b] + 12)) for a in A for b in A for c in A}
    def score(words):
        s = m = 0
        for w in words:
            for i in range(len(w)):
                s += p1[w[0]] if i == 0 else p2[w[:2]] if i == 1 else p3[w[i - 2:i + 1]]
                m += 1
        return s / m
    return score
def main():
    a, b = (fold(pathlib.Path(p).read_text(encoding="utf-8", errors="replace")) for p in sys.argv[1:3])
    score = model(a); held = b
    key = load_key(); res = {}
    letters = sorted({v for k, v in key.values() if k == "letter"})
    for name in CONTROLS + PRIMARY + SECONDARY:
        rng = random.Random(f"{SEED}:{name}")
        toks = tokens(name); rr = runs(toks, key)
        groups = [t for t in toks if not t.startswith("[")]
        plain = ["".join(key[g][1] for g in r) for r in rr]
        s = score(plain); null = []
        while len(null) < N:
            p = letters[:]; rng.shuffle(p); m = dict(zip(letters, p))
            null.append(score(["".join(m[x] for x in w) for w in plain]))
        eng = []
        for _ in range(N):
            ws = []
            for w in plain:
                i = rng.randrange(len(held) - len(w)); ws.append(held[i:i + len(w)])
            eng.append(score(ws))
        eng.sort(); floor = eng[N // 20 - 1]
        ge = sum(x >= s for x in null)
        verdict = "FITS" if ge == 0 and s >= floor else "DOES NOT FIT" if s < floor else "INCONCLUSIVE"
        kinds = Counter(key.get(g, ("absent",))[0] for g in groups)
        res[name] = dict(groups=len(groups), letter_groups=sum(map(len, plain)), runs=len(plain), score=round(s, 3),
            shuffled_mean=round(sum(null) / N, 3), shuffled_max=round(max(null), 3), shuffled_ge=ge,
            english_5pc=round(floor, 3), english_median=round(eng[N // 2], 3),
            word=kinds["word"], blank=kinds["blank"], null=kinds["null"], absent=kinds["absent"], verdict=verdict)
        print(name, json.dumps(res[name]))
        dec = []
        for t in toks:
            k, v = key.get(t, ("absent", "")) if not t.startswith("[") else ("clear", t)
            dec.append(t if k == "clear" else v if k == "letter" else "." if k == "null" else "{" + (v or "?" + t) + "}")
        res[name]["output"] = " ".join(dec)
    (HERE / "results.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
if __name__ == "__main__": main()
