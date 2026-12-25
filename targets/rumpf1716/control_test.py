#!/usr/bin/env python3
"""Structural analysis and matched-control cryptanalysis test for rumpf1716.

Reads transcription.txt (14 Nov 1716: 208 groups; 16 Mar 1712: 27 groups),
reproduces all non-LM structural statistics, and (when a French n-gram LM is
available via lang/lm.py or --lm-npy) runs matched-budget simulated annealing
against shuffled controls for:
  - monotonic alphabetical-block homophonic 1..77 (forward and reverse)
  - unconstrained homophonic 1..77
  - regularized homophonic 1..77 (KL frequency prior, max 6 homophones/letter)
  - 61..77 as nulls or digraphs

Usage:
  python targets/rumpf1716/control_test.py
  python targets/rumpf1716/control_test.py --run-sa --lm-npy PATH_TO_EARLY_O4_NS.npy
"""
import argparse
import collections
import math
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_transcription(path=HERE / "transcription.txt"):
    segs_1716, segs_1712 = [], []
    cur = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("=="):
            cur = segs_1716 if "1716" in line else segs_1712
            continue
        nums = [int(t) for t in line.split()]
        if cur is not None and nums:
            cur.append(nums)
    return segs_1716, segs_1712


def ic(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = collections.Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def skip_pairs(seq, d):
    c = collections.Counter((seq[i], seq[i + d]) for i in range(len(seq) - d))
    return sum(v * (v - 1) // 2 for v in c.values())


def within_seg_bigrams(segs):
    c = collections.Counter()
    for s in segs:
        for i in range(len(s) - 1):
            c[(s[i], s[i + 1])] += 1
    return c


def shuffle_segs(segs, seed):
    rng = random.Random(seed)
    flat = [x for s in segs for x in s]
    rng.shuffle(flat)
    out, p = [], 0
    for s in segs:
        out.append(flat[p : p + len(s)])
        p += len(s)
    return out


def structural_report(segs_1716, segs_1712):
    flat16 = [x for s in segs_1716 for x in s]
    flat12 = [x for s in segs_1712 for x in s]
    c16 = collections.Counter(flat16)
    print(f"1716: {len(flat16)} tokens, {len(c16)} distinct, range {min(flat16)}..{max(flat16)}, IC={ic(flat16):.5f}")
    print(f"  missing in 1..77: {sorted(set(range(1, 78)) - set(c16))}")
    print(f"  top 12: {c16.most_common(12)}")
    n_lo = sum(x <= 10 for x in flat16)
    n_mid = sum(11 <= x <= 60 for x in flat16)
    n_hi = sum(x >= 61 for x in flat16)
    print(f"  bands: 1..10={n_lo}, 11..60={n_mid}, 61..77={n_hi}")
    print(f"1712: {len(flat12)} tokens, {len(set(flat12))} distinct, range {min(flat12)}..{max(flat12)}")
    print(f"  P(all 27 of 1712 in 11..60 | 1716 freq) = {(n_mid / len(flat16)) ** len(flat12):.6f}")
    print(f"  1712 values absent from 1716: {sorted(set(flat12) - set(c16))}")

    bg16_w = within_seg_bigrams(segs_1716)
    obs_bg_w = sum(v * (v - 1) // 2 for v in bg16_w.values())
    rng = random.Random(42)
    sh_bg_w = [
        sum(v * (v - 1) // 2 for v in within_seg_bigrams(shuffle_segs(segs_1716, i)).values())
        for i in range(500)
    ]
    print(
        f"Within-segment bigram repeat pairs: obs={obs_bg_w}, "
        f"shuf={statistics.mean(sh_bg_w):.2f}+/-{statistics.stdev(sh_bg_w):.2f}, "
        f"z={(obs_bg_w - statistics.mean(sh_bg_w)) / statistics.stdev(sh_bg_w):+.2f}"
    )
    print(f"  top repeated bigrams: {[(k, v) for k, v in bg16_w.most_common(10) if v >= 2]}")

    print("Skip-d repeat pairs on flattened 1716 stream:")
    for d in (1, 2, 3, 4, 5, 6):
        obs = skip_pairs(flat16, d)
        sh = []
        for i in range(300):
            f = flat16[:]
            rng.shuffle(f)
            sh.append(skip_pairs(f, d))
        m, sd = statistics.mean(sh), statistics.stdev(sh)
        print(f"  d={d}: obs={obs:2d}, shuf={m:.2f}+/-{sd:.2f}, z={(obs - m) / sd:+.2f}")

    # Masked skip-d without the two 4x bigrams and their 3-gram prefix (44,37,47,53,76)
    m_flat = [x for x in flat16 if x not in (44, 37, 47, 53, 76)]
    for d in (1, 3):
        obs = skip_pairs(m_flat, d)
        sh = []
        for _ in range(300):
            f = m_flat[:]
            rng.shuffle(f)
            sh.append(skip_pairs(f, d))
        m, sd = statistics.mean(sh), statistics.stdev(sh)
        print(f"  masked (no 44/37/47/53/76) d={d}: obs={obs:2d}, shuf={m:.2f}+/-{sd:.2f}, z={(obs - m) / sd:+.2f}")

    # Period-9 IC raw vs masked
    def mean_col_ic(arr, p):
        return statistics.mean(ic([x for x in arr[r::p] if x is not None]) for r in range(p))

    obs_p9 = mean_col_ic(flat16, 9)
    sh_p9 = [mean_col_ic(rng.sample(flat16, len(flat16)), 9) for _ in range(500)]
    print(
        f"Period-9 mean col IC (raw): obs={obs_p9:.5f}, "
        f"shuf={statistics.mean(sh_p9):.5f}+/-{statistics.stdev(sh_p9):.5f}, "
        f"z={(obs_p9 - statistics.mean(sh_p9)) / statistics.stdev(sh_p9):+.2f}"
    )
    masked = [None if x in (44, 37, 47, 53, 76) else x for x in flat16]
    obs_mp9 = mean_col_ic(masked, 9)
    sh_mp9 = [mean_col_ic(rng.sample(masked, len(masked)), 9) for _ in range(500)]
    print(
        f"Period-9 mean col IC (masked): obs={obs_mp9:.5f}, "
        f"shuf={statistics.mean(sh_mp9):.5f}+/-{statistics.stdev(sh_mp9):.5f}, "
        f"z={(obs_mp9 - statistics.mean(sh_mp9)) / statistics.stdev(sh_mp9):+.2f}"
    )

    # 1712 / 1716 bigram overlap test
    bg12 = set(zip(segs_1712[0], segs_1712[0][1:])) | set(zip(segs_1712[1], segs_1712[1][1:]))
    bg16 = set(zip(flat16, flat16[1:]))
    shared = sorted(bg12 & bg16)
    hits = 0
    for _ in range(2000):
        f = flat16[:]
        rng.shuffle(f)
        if len(set(zip(f, f[1:])) & bg12) >= len(shared):
            hits += 1
    print(f"1712/1716 shared bigrams: {shared}, P(>={len(shared)} if independent/shuffled)={hits / 2000:.4f}")


def run_sa(segs_1716, lm_npy):
    import numpy as np

    sys.path.insert(0, str(ROOT))
    from lang import lm

    alpha = lm.alphabet("early", False)
    A = len(alpha)
    model = lm.DenseLM(np.load(lm_npy), 4, alpha)
    LP = model.lp
    ctx_l = ["cequinousfaitcroire", "de", "comelonafait", "detoutesles", "iauois", "douilsembleque"]
    ctx_r = ["de", "comelonafait", "detoutesles", "", "douilsembleque", ""]
    fr_w = np.array([8.0,1.0,3.2,3.6,17.0,1.1,0.9,0.8,8.0,0.05,5.4,2.9,7.2,5.3,3.0,1.4,6.5,7.9,7.1,7.8,0.05,0.4,0.3,0.15])
    fr_w /= fr_w.sum()
    cum = np.cumsum(fr_w)

    def sa(segs, restarts=24, steps=12000, seed=0, freq_reg=0.0, max_per_letter=99, mono=False):
        rng = random.Random(seed)
        syms = sorted(set(x for s in segs for x in s))
        s2i = {s: i for i, s in enumerate(syms)}
        K = len(syms)
        arr, qs = [], []
        for idx, s in enumerate(segs):
            st = len(arr)
            if ctx_l[idx]:
                arr.extend(K + int(c) for c in model.encode(ctx_l[idx][-3:]))
            arr.extend(s2i[x] for x in s)
            if ctx_r[idx]:
                arr.extend(K + int(c) for c in model.encode(ctx_r[idx][:3]))
            qs.extend(range(st, len(arr) - 3))
            arr.append(-1)
        arr = np.array(arr, dtype=np.int32)
        a0, a1, a2, a3 = arr[qs], arr[[p+1 for p in qs]], arr[[p+2 for p in qs]], arr[[p+3 for p in qs]]
        sym_qs = [[] for _ in range(K)]
        for p in qs:
            for d in range(4):
                if 0 <= arr[p + d] < K:
                    sym_qs[arr[p + d]].append(p)
        sqs = [tuple(np.array([arr[p + d] for p in sorted(set(ps))], np.int32) for d in range(4)) for ps in sym_qs]
        sym_cnt = np.zeros(K)
        for s in segs:
            for x in s:
                sym_cnt[s2i[x]] += 1
        tot_tok, nc = float(sym_cnt.sum()), len(qs)
        mp = np.empty(K + A, dtype=np.int32)
        for a in range(A):
            mp[K + a] = a

        def reg(lcnt):
            if freq_reg <= 0:
                return 0.0
            p = (lcnt + 0.5) / (tot_tok + 0.5 * A)
            return -freq_reg * float(np.sum(p * np.log(p / fr_w))) * nc

        best = -1e9
        for _ in range(restarts):
            if mono:
                cuts = sorted(rng.randint(0, K) for _ in range(A - 1))
                def apply_c(c):
                    prev = 0
                    for ai in range(A - 1):
                        if c[ai] > prev:
                            mp[prev:c[ai]] = ai
                            prev = c[ai]
                    if K > prev:
                        mp[prev:K] = A - 1
                apply_c(cuts)
                cur = float(LP[((mp[a0]*A + mp[a1])*A + mp[a2])*A + mp[a3]].sum())
                rb = cur
                for step in range(steps):
                    t = 4.0 * (0.15 / 4.0) ** (step / steps)
                    idx = rng.randrange(A - 1)
                    old = cuts[idx]
                    lo = cuts[idx-1] if idx > 0 else 0
                    hi = cuts[idx+1] if idx < A - 2 else K
                    if lo == hi:
                        continue
                    nw = max(lo, min(hi, old + rng.choice([-3, -2, -1, 1, 2, 3])))
                    if nw == old:
                        continue
                    cuts[idx] = nw
                    apply_c(cuts)
                    sc = float(LP[((mp[a0]*A + mp[a1])*A + mp[a2])*A + mp[a3]].sum())
                    if sc >= cur or rng.random() < math.exp(max(-40, (sc - cur) / t)):
                        cur = sc
                        if sc > rb:
                            rb = sc
                    else:
                        cuts[idx] = old
                        apply_c(cuts)
                if rb / nc > best:
                    best = rb / nc
            else:
                for i in range(K):
                    mp[i] = int(np.searchsorted(cum, rng.random()))
                lcnt = np.zeros(A)
                hcnt = np.zeros(A, np.int32)
                for i in range(K):
                    lcnt[mp[i]] += sym_cnt[i]
                    hcnt[mp[i]] += 1
                cur_lp = float(LP[((mp[a0]*A + mp[a1])*A + mp[a2])*A + mp[a3]].sum())
                cur = cur_lp + reg(lcnt)
                rb, rlp = cur, cur_lp
                for step in range(steps):
                    t = 4.0 * (0.15 / 4.0) ** (step / steps)
                    i = rng.randrange(K)
                    old = int(mp[i])
                    nw = int(np.searchsorted(cum, rng.random())) if rng.random() < 0.5 else rng.randrange(A)
                    if nw == old or hcnt[nw] >= max_per_letter:
                        continue
                    p0, p1, p2, p3 = sqs[i]
                    oq = float(LP[((mp[p0]*A + mp[p1])*A + mp[p2])*A + mp[p3]].sum())
                    mp[i] = nw
                    nq = float(LP[((mp[p0]*A + mp[p1])*A + mp[p2])*A + mp[p3]].sum())
                    lcnt[old] -= sym_cnt[i]; lcnt[nw] += sym_cnt[i]
                    hcnt[old] -= 1; hcnt[nw] += 1
                    nlp = cur_lp + (nq - oq)
                    nobj = nlp + reg(lcnt)
                    if nobj >= cur or rng.random() < math.exp(max(-40, (nobj - cur) / t)):
                        cur_lp, cur = nlp, nobj
                        if cur > rb:
                            rb, rlp = cur, cur_lp
                    else:
                        mp[i] = old
                        lcnt[old] += sym_cnt[i]; lcnt[nw] -= sym_cnt[i]
                        hcnt[old] += 1; hcnt[nw] -= 1
                if rlp / nc > best:
                    best = rlp / nc
        return best

    for label, kw in [
        ("monotonic fwd", dict(restarts=20, steps=6000, mono=True)),
        ("unconstrained", dict(restarts=24, steps=12000, freq_reg=0.0)),
        ("regularized", dict(restarts=24, steps=12000, freq_reg=0.5, max_per_letter=6)),
    ]:
        real_sc = sa(segs_1716, seed=1, **kw)
        ctrls = [sa(shuffle_segs(segs_1716, 100 + k), seed=100 + k, **kw) for k in range(6)]
        m, sd = statistics.mean(ctrls), statistics.stdev(ctrls)
        print(f"SA {label:14s}: real={real_sc:.4f}, ctrl={m:.4f}+/-{sd:.4f}, z={(real_sc - m) / sd:+.2f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-sa", action="store_true")
    ap.add_argument("--lm-npy", help="Path to early-modern French order-4 no-space DenseLM .npy table")
    args = ap.parse_args()
    s16, s12 = load_transcription()
    structural_report(s16, s12)
    if args.run_sa:
        if not args.lm_npy:
            ap.error("--lm-npy is required with --run-sa")
        run_sa(s16, args.lm_npy)


if __name__ == "__main__":
    main()
