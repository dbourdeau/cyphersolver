#!/usr/bin/env python3
"""Derive a two-digit table from cipher/translation pairs, then test it. Criterion: CRITERION.md.

python3 -I -B derive.py
"""
import collections, math, random, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../siblings_1885"))
import align as A

def doc(n):
    here = os.path.dirname(os.path.abspath(__file__))
    t = A.read_cipher(f"{here}/cipher_{n}.txt")
    text = " ".join(l for l in open(f"{here}/plain_{n}.txt", encoding="utf-8") if not l.startswith("#"))
    text = text.replace("-\n ", "")
    return t, "".join(A.letters(w) for w in text.split())   # abbreviations kept: they are enciphered as written

def em_align(toks, plain, score):
    n, m = len(toks), len(plain)
    S = [[-1e18] * (m + 1) for _ in range(n + 1)]
    B = [[None] * (m + 1) for _ in range(n + 1)]
    S[0][0] = 0.0
    for i in range(n + 1):
        for j in range(m + 1):
            s = S[i][j]
            if s < -1e17:
                continue
            def put(a, b, v):
                if s + v > S[a][b]:
                    S[a][b], B[a][b] = s + v, (i, j)
            if i < n:
                g, c = toks[i]
                if j < m:
                    put(i + 1, j + 1, score(g.rstrip("?"), plain[j]) if g else (3 if c == plain[j] else -4))
                if g and plain[j:j + 2] in ("ch", "ll"):
                    put(i + 1, j + 2, score(g.rstrip("?"), plain[j:j + 2]))
                put(i + 1, j, -4)
            if j < m:
                put(i, j + 1, -4)
    out = [""] * n
    i, j = n, m
    while i or j:
        a, b = B[i][j]
        if a < i:
            out[a] = plain[b:j]
        i, j = a, b
    return out

def derive(docs, rounds=20):
    counts = collections.defaultdict(collections.Counter)
    freq = collections.Counter(c for _, p in docs for c in p)
    total = sum(freq.values())
    def score(g, u):
        if not counts:
            return 0.0
        c = counts[g]
        p = (c[u] + 0.02) / (sum(c.values()) + 0.02 * 30)
        base = (freq[u] / total) if len(u) == 1 else 0.01
        return max(-4.0, min(4.0, math.log(p / max(base, 0.005))))
    for _ in range(rounds):
        outs = [em_align(t, p, score) for t, p in docs]
        new = collections.defaultdict(collections.Counter)
        for (t, _), o in zip(docs, outs):
            for (g, _c), u in zip(t, o):
                if g and u:
                    new[g.rstrip("?")][u] += 1
        counts = new
    major = {g: c.most_common(1)[0][0] for g, c in counts.items()}
    obs = collections.defaultdict(collections.Counter)
    for (t, _), o in zip(docs, outs):
        val = [c if g is None else major.get(g.rstrip("?")) for g, c in t]
        for k, (g, _c) in enumerate(t):
            if g and A.sure(t, val, o, k):
                obs[g][o[k]] += 1
    conf = {g: next(iter(c)) for g, c in obs.items() if len(c) == 1 and sum(c.values()) >= 2}
    return conf, obs

def agreeing(key, toks, plain):
    obs, agree, total = A.run(key, [("595", toks, plain)])
    return agree, total

def main():
    train = [doc("573"), doc("576")]
    key, _ = derive(train)
    print(f"training key (573 + 576): {len(key)} confirmed groups")
    t, p = doc("595")
    agree, total = agreeing(key, t, p)
    groups = [g for g, _ in t if g]
    known = sum(1 for g in groups if g.rstrip("?") in key)
    rng = random.Random(1885)
    ks, ctl = list(key), []
    for _ in range(200):
        v = [key[g] for g in ks]
        rng.shuffle(v)
        ctl.append(agreeing(dict(zip(ks, v)), t, p)[0])
    rate = agree / total if total else 0.0
    ok = rate >= 0.90 and agree > max(ctl)
    print(f"test on 595: {agree}/{total} = {rate:.3f} sure occurrences agree; best permuted key {max(ctl)} agreeing")
    print(f"coverage of 595: {known} of {len(groups)} groups are in the training key")
    print("verdict:", "PASS" if ok else "FAIL")
    if not ok:
        return
    full, obs = derive(train + [(t, p)])
    print(f"all three: {len(full)} confirmed groups")
    for g in sorted(obs):
        state = "confirmed" if g in full else ("seen once" if sum(obs[g].values()) == 1 else "conflict")
        print(f"{g}\t{dict(obs[g])}\t{state}")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "key_clave1.tsv"), "w", encoding="utf-8") as f:
        f.write("# group\tletter\tsure occurrences on DLI.3.573, 576, 595 (confirmed values only)\n")
        for g in sorted(full):
            f.write(f"{g}\t{full[g]}\t{sum(obs[g].values())}\n")

if __name__ == "__main__":
    main()
