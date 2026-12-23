"""Do the key's MEANINGS fit the clear words around them in telegrams that did not give them?
colonial_contexts.txt: clear words as they stand on the sheets, with known groups in braces (modernised spelling, unknown groups left out).
Score: Portuguese letter model of lang/ (pt-modern); control: the same values dealt out at random among the same groups, 2,000 times."""
import json, random, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[2])); sys.stdout.reconfigure(encoding="utf-8")
from lang import lm
m = lm.load("pt-modern"); random.seed(2)
K = json.loads((H / "keys.json").read_text(encoding="utf8"))["colonial_1916_17"]
K = {k: re.split(r"[/,]", re.sub(r"\(.*?\)|-|\?", "", v))[0].strip() for k, v in K.items()}
L = [l.split("|") for l in (H / "colonial_contexts.txt").read_text(encoding="utf8").splitlines()]
gs = sorted({g for _, t in L for g in re.findall(r"\{(\d+)\}", t)}); miss = [g for g in gs if g not in K]
gs = [g for g in gs if g in K]
def sc(k):
    T = [re.sub(r"\{(\d+)\}", lambda x: k.get(x[1], ""), t) for _, t in L]
    n = [lm.norm(t, "modern") for t in T]; return sum(m.per_char(x) * len(x) for x in n) / sum(map(len, n))
real = sc(K); c = []
for _ in range(2000):
    v = [K[g] for g in gs]; random.shuffle(v); c.append(sc(dict(zip(gs, v))))
mu = sum(c) / len(c); sd = (sum((x - mu) ** 2 for x in c) / len(c)) ** .5
print(f"{len(L)} contexts, {len(gs)} different groups (no value: {miss}); true key {real:.4f} per letter, shuffled mean {mu:.4f} sd {sd:.4f} best {max(c):.4f}; z={(real-mu)/sd:.1f}; shuffles as good: {sum(x>=real for x in c)}/2000")
# Second scorer, written after the first gave no difference: junction score only. For each slot, the letters 10 before + value + 10 after,
# minus the value scored alone, so that a frequent group with a common or rare word does not swamp the comparison.
def jn(k):
    s = 0; n = 0
    for _, t in L:
        P = re.split(r"\{(\d+)\}", t)
        w = [k.get(x, "") if i % 2 else x for i, x in enumerate(P)]
        for i in range(1, len(P), 2):
            if P[i] not in k: continue
            a = lm.norm(" ".join(w[:i]), "modern").strip()[-10:]; b = lm.norm(" ".join(w[i + 1:]), "modern").strip()[:10]; v = lm.norm(w[i], "modern").strip()
            full = f"{a} {v} {b}".strip(); s += m.per_char(full) * len(full) - m.per_char(v) * len(v); n += 1
    return s / n
real = jn(K); c = []
for _ in range(2000):
    v = [K[g] for g in gs]; random.shuffle(v); c.append(jn(dict(zip(gs, v))))
mu = sum(c) / len(c); sd = (sum((x - mu) ** 2 for x in c) / len(c)) ** .5
print(f"junction score: true key {real:.3f}, shuffled mean {mu:.3f} sd {sd:.3f}; z={(real-mu)/sd:.1f}; shuffles as good: {sum(x>=real for x in c)}/2000")
