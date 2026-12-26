#!/usr/bin/env python3
"""Held-out test of the grid. Usage: python3 -I -B grid_test.py CORPUS_DIR TRANSCRIPTION"""
import collections, importlib.util, math, pathlib, random, re, sys, unicodedata

sp = importlib.util.spec_from_file_location("grid", pathlib.Path(__file__).with_name("grid.py"))
G = importlib.util.module_from_spec(sp); sp.loader.exec_module(G)
IROHA = list("イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス")
MAP = {"ン": "ム", "オ": "ヲ", "ヰ": "イ", "ヱ": "エ", "ッ": "ツ", "ャ": "ヤ", "ュ": "ユ", "ョ": "ヨ"}


def signs(s):
    s = unicodedata.normalize("NFD", s)
    return [MAP.get(c, c) for c in s if MAP.get(c, c) in IROHA]


def corpus(d):
    seqs = []
    for p in sorted(pathlib.Path(d).iterdir()):
        t = p.read_text(encoding="utf-8")
        if p.name.startswith("ito1894"):
            seqs.append(signs("".join(l.split("\t")[2] for l in t.splitlines()[1:] if l.count("\t") >= 2)))
        else:
            for l in t.splitlines():
                if not l.startswith(("#", "==")):
                    for run in re.findall(r"[\u30A1-\u30F6\u3099\u309A\u309B\u309C]+", l):
                        q = signs(run)
                        if len(q) >= 4:
                            seqs.append(q)
    return [q for q in seqs if q]


seqs = corpus(sys.argv[1])
c1, c2 = collections.Counter(), collections.Counter()
for q in seqs:
    c1.update(q); c2.update(zip(q, q[1:]))
n = sum(c1.values())
U = {a: math.log((c1[a] + .5) / (n + 22)) for a in IROHA}
B = {(a, b): math.log((c2[a, b] + .25) / (c1[a] + 11)) for a in IROHA for b in IROHA}
LOWU, LOWB = min(U.values()), min(B.values())
norm = lambda ch: signs(ch)[0] if ch and signs(ch) else None


def T(toks, seq):
    uni, bi, prev = [], [], None                # prev = (sign or None, is_group)
    for k, v in toks:
        if k not in "gk":
            prev = None; continue
        s = seq[v] if k == "g" else norm(v)
        if k == "g":
            uni.append(U[s] if s else LOWU)
        if prev and (k == "g" or prev[1]):
            bi.append(B[prev[0], s] if prev[0] and s else LOWB)
        prev = (s, k == "g")
    return sum(uni) / len(uni) + (sum(bi) / len(bi) if bi else 0)


base = [norm(x) for x in G.SEQ]
rng = random.Random(18770312)
print("corpus signs", n)
for name, text in G.sections(sys.argv[2]).items():
    tk = G.tokens(text)
    ng = sum(k == "g" for k, _ in tk)
    print(f"\n{name}: {ng} grid groups, {len({v for k, v in tk if k == 'g'})} different, {sum(k == 'w' for k, _ in tk)} word groups, {sum(k == 'k' for k, _ in tk)} plain kana")
    if not ng:
        continue
    t0 = T(tk, base)
    rot = sorted(((T(tk, base[r:] + base[:r]), r) for r in range(90)), reverse=True)
    null = []
    for _ in range(5000):
        p = base[:]; rng.shuffle(p); null.append(T(tk, p))
    print(f"  rule T={t0:.4f}; rank among 90 rotations {[r for _, r in rot].index(0) + 1}; best other rotation {max(t for t, r in rot if r):.4f}")
    print(f"  permutations: max {max(null):.4f}, mean {sum(null) / 5000:.4f}; p = {(sum(x >= t0 for x in null) + 1) / 5001:.5f}")
