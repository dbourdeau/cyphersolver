#!/usr/bin/env python3
"""Unbiased statistical controls for asfalt1946 (16 UPA TV-14 'Asfalt' monthly returns, 1946).

Tests:
1. Full-corpus accounting balance (a + b - v = g) across all 33 active multi-row columns:
   - Compares strip(1,1) against every alternative strip width (lead 0..3, trail 0..3).
   - 5,000-trial random same-width numeric table null under strip(1,1).
2. Split-unit cross-validation (strictly out-of-sample):
   - Learn optimal strip width strictly on Sub-unit 39 alone -> test cold on Sub-units 40+41.
   - Learn optimal strip width strictly on Sub-units 40+41 alone -> test cold on Sub-unit 39.
   - Each held-out split tested against 5,000 random same-width numeric tables.
3. Cross-month balance continuity (closing row g of month t == opening row a of month t+1)
   across all four unit-platoon tracks (279 legible pairs, including 16 pairs whose framing
   digits changed between months).
"""
import collections, os, random, statistics

HERE = os.path.dirname(os.path.abspath(__file__))

U39_DOCS = {28207, 28208, 28210, 28211, 28212, 28213, 28215, 28216}
U40_41_DOCS = {28218, 28219, 28220, 28222, 28223, 28224, 28225, 28226}
TRACKS = [
    ("Sub-unit 39, Platoon 133", [28207, 28210, 28212, 28215]),
    ("Sub-unit 39, Platoon 134", [28208, 28211, 28213, 28216]),
    ("Sub-unit 40", [28218, 28219, 28220, 28222]),
    ("Sub-unit 41", [28223, 28224, 28225, 28226]),
]


def load_cells():
    cells = {}
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            cid, raw = s.split("\t")
            doc_s, tbl, col_s, row = cid.split("_")
            cells[(int(doc_s), tbl, row, col_s[1:])] = raw
    return cells


def decode_strip(raw, lead, trail):
    if "?" in raw or len(raw) <= lead + trail:
        return None
    sub = raw[lead:len(raw) - trail if trail > 0 else len(raw)]
    return int(sub) if sub.isdigit() else None


def get_active_cols(cells, docset=None):
    by_col = collections.defaultdict(dict)
    for (doc, tbl, row, col), raw in cells.items():
        if docset is not None and doc not in docset:
            continue
        by_col[(doc, tbl, col)][row] = raw
    active = []
    for (doc, tbl, col), rmap in sorted(by_col.items()):
        if ("b" in rmap or "v" in rmap) and "a" in rmap:
            if any("?" in v for v in rmap.values()):
                continue
            # Exclude 28222 P cols 18/19 where row g is physically cut off below the scan edge
            if doc == 28222 and tbl == "P" and col in ("18", "19"):
                continue
            active.append(((doc, tbl, col), rmap))
    return active


def score_rule(active, lead, trail):
    bal = 0
    for _, rmap in active:
        a = decode_strip(rmap["a"], lead, trail)
        b = decode_strip(rmap["b"], lead, trail) if "b" in rmap else 0
        v = decode_strip(rmap["v"], lead, trail) if "v" in rmap else 0
        g = decode_strip(rmap["g"], lead, trail) if "g" in rmap else 0
        if None not in (a, b, v, g) and a + b - v == g:
            bal += 1
    return bal


def run_null(active, lead, trail, trials=5000, seed=20261229):
    rng = random.Random(seed)
    def rand_same_width(raw):
        return "".join(str(rng.randint(1 if i == 0 else 0, 9)) for i in range(len(raw)))
    scores = []
    for _ in range(trials):
        bal = 0
        for _, rmap in active:
            a = decode_strip(rand_same_width(rmap["a"]), lead, trail)
            b = decode_strip(rand_same_width(rmap["b"]), lead, trail) if "b" in rmap else 0
            v = decode_strip(rand_same_width(rmap["v"]), lead, trail) if "v" in rmap else 0
            g = decode_strip(rand_same_width(rmap["g"]), lead, trail) if "g" in rmap else 0
            if None not in (a, b, v, g) and a + b - v == g:
                bal += 1
        scores.append(bal)
    mu = statistics.mean(scores)
    sd = statistics.stdev(scores)
    real = score_rule(active, lead, trail)
    z = (real - mu) / sd if sd > 0 else float("inf")
    ge = sum(1 for x in scores if x >= real)
    p = (ge + 1) / (trials + 1)
    return real, len(active), mu, sd, max(scores), z, ge, p


def best_rule_on(active):
    cands = [(l, t) for l in range(4) for t in range(4) if l + t <= 4]
    return max(cands, key=lambda lt: (score_rule(active, lt[0], lt[1]), -(lt[0] + lt[1])))


def main():
    cells = load_cells()
    active_all = get_active_cols(cells)
    print(f"=== 1. FULL CORPUS ACCOUNTING BALANCE ({len(active_all)} active columns) ===")
    for lead in range(4):
        for trail in range(4):
            if lead + trail > 4:
                continue
            print(f"  strip({lead},{trail}): {score_rule(active_all, lead, trail):2d}/{len(active_all)}")
    real, n, mu, sd, mx, z, ge, p = run_null(active_all, 1, 1, trials=5000, seed=20261229)
    print(f"  5,000-trial random same-width null under strip(1,1): true={real}/{n}, null={mu:.3f} +/- {sd:.3f} (max={mx}), z={z:.2f}, exceed={ge}/5000, p={p:.6f}")

    print("\n=== 2. SPLIT-UNIT OUT-OF-SAMPLE CROSS-VALIDATION ===")
    ac39 = get_active_cols(cells, U39_DOCS)
    ac4041 = get_active_cols(cells, U40_41_DOCS)
    r39 = best_rule_on(ac39)
    r4041 = best_rule_on(ac4041)
    t1 = run_null(ac4041, r39[0], r39[1], trials=5000, seed=20261230)
    t2 = run_null(ac39, r4041[0], r4041[1], trials=5000, seed=20261231)
    print(f"  Train Sub-unit 39 -> best=strip{r39} ({score_rule(ac39, *r39)}/{len(ac39)}) -> cold test Sub-units 40+41: {t1[0]}/{t1[1]}, null={t1[2]:.3f} +/- {t1[3]:.3f} (max={t1[4]}), z={t1[5]:.2f}, exceed={t1[6]}/5000")
    print(f"  Train Sub-units 40+41 -> best=strip{r4041} ({score_rule(ac4041, *r4041)}/{len(ac4041)}) -> cold test Sub-unit 39: {t2[0]}/{t2[1]}, null={t2[2]:.3f} +/- {t2[3]:.3f} (max={t2[4]}), z={t2[5]:.2f}, exceed={t2[6]}/5000")

    print("\n=== 3. CROSS-MONTH BALANCE CONTINUITY (prev g == next a) ===")
    pairs = []
    for name, docs in TRACKS:
        for d1, d2 in zip(docs, docs[1:]):
            for (doc, tbl, row, col), raw1 in cells.items():
                if doc == d1 and row == "g" and "?" not in raw1:
                    raw2 = cells.get((d2, tbl, "a", col))
                    if raw2 and "?" not in raw2:
                        pairs.append((raw1, raw2))
    for lead, trail in [(1, 1), (0, 0), (1, 0), (0, 1), (2, 1), (1, 2), (2, 2)]:
        m = sum(1 for r1, r2 in pairs if decode_strip(r1, lead, trail) is not None and decode_strip(r1, lead, trail) == decode_strip(r2, lead, trail))
        diff = [(r1, r2) for r1, r2 in pairs if r1 != r2]
        md = sum(1 for r1, r2 in diff if decode_strip(r1, lead, trail) is not None and decode_strip(r1, lead, trail) == decode_strip(r2, lead, trail))
        print(f"  strip({lead},{trail}): {m}/{len(pairs)} ({100*m/len(pairs):.1f}%) | framing-changed pairs: {md}/{len(diff)}")


if __name__ == "__main__":
    main()
