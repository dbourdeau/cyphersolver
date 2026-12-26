#!/usr/bin/env python3
"""Order test of PREREG.md. Usage: python3 order_test.py pairs.tsv > order_test.json"""
import csv, itertools, json, random, sys

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter="\t"))


def ranks(codes, start):
    return [(c - start) % 10000 for c in codes]


def share(pos, vals):
    n = len(vals)
    ok = sum((pos[i] < pos[j]) == (vals[i] < vals[j])
             for i in range(n) for j in range(i + 1, n))
    return ok / (n * (n - 1) / 2)


def best(codes, vals):
    return max((share(ranks(codes, s), vals), s) for s in codes)


def test(sel, n_controls, seed):
    codes = [int(r["code"]) for r in sel]
    vals = [r["value"] for r in sel]
    real, start = best(codes, vals)
    # controls: same statistic on pre-ranked positions, for speed
    n = len(codes)
    order = sorted(range(n), key=lambda i: codes[i])
    v = sorted(vals)
    base = [v.index(vals[i]) for i in order]
    rng = random.Random(seed)
    pairs = n * (n - 1) / 2

    def fast(p):
        inv = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        low = inv
        for k in range(n - 1):          # move the first element to the end
            less = sum(x < p[k] for x in p)
            inv += (n - 1 - less) - less
            low = min(low, inv)
        return 1 - low / pairs

    assert abs(fast(base) - real) < 1e-12
    hits, top, tot = 0, 0.0, 0.0
    for _ in range(n_controls):
        q = base[:]
        rng.shuffle(q)
        s = fast(q)
        hits += s >= real - 1e-12
        top = max(top, s)
        tot += s
    return {"n": n, "score": round(real, 4), "start": start, "controls": n_controls,
            "at_or_above": hits, "best_control": round(top, 4),
            "mean_control": round(tot / n_controls, 4),
            "order": [f"{codes[i]} {vals[i]}" for i in
                      sorted(range(n), key=lambda i: (codes[i] - start) % 10000)]}


W = [r for r in rows if r["class"] == "W"]
F = [r for r in rows if r["class"] in "WF"]
out = {"W": test(W, 100000, 18950610), "W_and_F": test(F, 20000, 18950610)}
a = [r for r in W if r["telegram"] == "14266"]
b = [r for r in W if r["telegram"] == "14267"]
_, s = best([int(r["code"]) for r in a], [r["value"] for r in a])
pos = ranks([int(r["code"]) for r in b], s)
vals = [r["value"] for r in b]
sc = share(pos, vals)
perms = [share(pos, p) for p in itertools.permutations(vals)]
out["cross"] = {"start_from_14266": s, "score_14267": round(sc, 4),
                "orders": len(perms), "at_or_above": sum(x >= sc for x in perms)}
w = out["W"]
out["ordered"] = w["score"] >= 0.95 and w["at_or_above"] <= 10
print(json.dumps(out, indent=1, ensure_ascii=False))
