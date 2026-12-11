#!/usr/bin/env python3
"""Strictly L01-L11-only ciphertext-only key refit for medici1460_2353 (ASF MAP CXIX 126).

Zero-leakage design (responding to Round 34 review on PR #1746):
  - Reads ONLY lines L01-L11 of ../transcription.txt (437 tokens; lines L12-L19 are never opened or scored).
  - Never reads ../key.tsv or any holdout file.
  - Fits ONLY symbols occurring >= 2 times in L01-L11 (44 symbols; single-occurrence hapaxes break 4-gram windows).
  - Optimizes strictly the Renaissance Italian 4-gram cross-entropy on L01-L11 (from lang/corpora/it-renaissance.txt
    and lang/corpora/it-nunziature.txt) via deterministic multi-start Simulated Annealing.
  - Writes key_v2_L01_L11_only.tsv for pre-registered out-of-sample measurement on untouched Blind Reader A (L12-L19).
"""

import math
import pathlib
import random
import sys
import time
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
TARGET_DIR = HERE.parent
REPO_ROOT = TARGET_DIR.parent.parent

ALPHA = "abcdefghilmnopqrstuz"
A2I = {c: i for i, c in enumerate(ALPHA)}
V = len(ALPHA)
DIGRAPHS = ["et", "qu", "ss", "tt", "ll", "ch"]
CANDS = list(ALPHA) + DIGRAPHS + [""]
CAND_IDS = {v: tuple(A2I[ch] for ch in v) for v in CANDS}
SINGLE_VALS = list(ALPHA)


def norm_it(text: str) -> str:
    text = text.lower().replace("j", "i").replace("v", "u")
    for a, b in [("à", "a"), ("è", "e"), ("é", "e"), ("ì", "i"), ("ò", "o"), ("ù", "u")]:
        text = text.replace(a, b)
    return "".join(c for c in text if c in A2I)


def build_lm():
    corpus_text = ""
    for fname in ("it-renaissance.txt", "it-nunziature.txt"):
        p = REPO_ROOT / "lang" / "corpora" / fname
        if p.exists():
            corpus_text += norm_it(p.read_text(encoding="utf-8", errors="ignore")[:3_000_000])
    if not corpus_text:
        raise FileNotFoundError("Italian corpora not found in lang/corpora/")

    c1 = [1.0] * V
    c2 = [0.5] * (V * V)
    c3 = [0.2] * (V ** 3)
    c4 = [0.05] * (V ** 4)
    arr = [A2I[ch] for ch in corpus_text]
    n_arr = len(arr)
    for i in range(n_arr):
        c1[arr[i]] += 1.0
    for i in range(n_arr - 1):
        c2[arr[i] * V + arr[i + 1]] += 1.0
    for i in range(n_arr - 2):
        c3[(arr[i] * V + arr[i + 1]) * V + arr[i + 2]] += 1.0
    for i in range(n_arr - 3):
        c4[((arr[i] * V + arr[i + 1]) * V + arr[i + 2]) * V + arr[i + 3]] += 1.0

    tot1 = sum(c1)
    p1 = [x / tot1 for x in c1]
    s2_cache = [sum(c2[c * V : (c + 1) * V]) for c in range(V)]
    s3_cache = [sum(c3[bc * V : (bc + 1) * V]) for bc in range(V * V)]

    logp4 = [0.0] * (V ** 4)
    for a in range(V):
        for b in range(V):
            ab = a * V + b
            for c in range(V):
                abc = ab * V + c
                bc = b * V + c
                base4 = abc * V
                s4 = sum(c4[base4 : base4 + V])
                for d in range(V):
                    prob = (
                        0.80 * (c4[base4 + d] / s4)
                        + 0.15 * (c3[bc * V + d] / s3_cache[bc])
                        + 0.04 * (c2[c * V + d] / s2_cache[c])
                        + 0.01 * p1[d]
                    )
                    logp4[base4 + d] = math.log2(prob)
    return p1, logp4, len(corpus_text)


def main():
    t0_wall = time.time()
    # Read strictly L01-L11 ONLY
    l1_11 = []
    for line in (TARGET_DIR / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s.startswith("L"):
            continue
        tag, rest = s.split(":", 1)
        if int(tag[1:]) <= 11:
            l1_11.extend(rest.strip().split())

    counts = Counter(l1_11)
    active_syms = [sym for sym, c in counts.most_common() if c >= 2]
    sym2id = {s: i for i, s in enumerate(active_syms)}
    seq = [sym2id.get(t, -1) for t in l1_11]
    sym_counts = [counts[s] for s in active_syms]
    n_sym = len(active_syms)

    p1, logp4, n_corp = build_lm()
    print(f"L01-L11 tokens: {len(l1_11)}, active symbols (>=2): {n_sym}, corpus chars: {n_corp}")

    def score_key(mapping):
        n_null_syms = 0
        n_null_toks = 0
        n_dig_syms = 0
        for i, val in enumerate(mapping):
            if val == "":
                n_null_syms += 1
                n_null_toks += sym_counts[i]
            elif len(val) == 2:
                n_dig_syms += 1
        if n_null_syms > 3 or n_null_toks > 25 or n_dig_syms > 6:
            return -1e9

        ids_map = [CAND_IDS[v] for v in mapping]
        total_lp = 0.0
        n_4g = 0
        char_counts = [0] * V
        tot_chars = 0
        buf = []
        for tok in seq:
            if tok == -1:
                if len(buf) >= 4:
                    for k in range(len(buf) - 3):
                        total_lp += logp4[((buf[k] * V + buf[k + 1]) * V + buf[k + 2]) * V + buf[k + 3]]
                    n_4g += len(buf) - 3
                buf.clear()
            else:
                for ch in ids_map[tok]:
                    buf.append(ch)
                    char_counts[ch] += 1
                    tot_chars += 1
        if len(buf) >= 4:
            for k in range(len(buf) - 3):
                total_lp += logp4[((buf[k] * V + buf[k + 1]) * V + buf[k + 2]) * V + buf[k + 3]]
            n_4g += len(buf) - 3

        if n_4g < 200 or tot_chars < 300:
            return -1e9

        avg_lp = total_lp / n_4g
        kl = 0.0
        for i in range(V):
            q = (char_counts[i] + 0.5) / (tot_chars + 0.5 * V)
            kl += p1[i] * math.log2(p1[i] / q)
        pen = 0.010 * n_null_syms + 0.008 * n_dig_syms + 1.2 * kl
        return avg_lp - pen

    def run_sa(seed: int, steps: int = 80000):
        rng = random.Random(seed)
        mapping = [rng.choices(SINGLE_VALS, weights=p1, k=1)[0] for _ in range(n_sym)]
        cur = score_key(mapping)
        best = cur
        best_map = mapping[:]
        t_start, t_end = 0.25, 0.003
        for step in range(steps):
            temp = t_start * ((t_end / t_start) ** (step / steps))
            if rng.random() < 0.72:
                idx = rng.randrange(n_sym)
                old = mapping[idx]
                r2 = rng.random()
                if r2 < 0.80:
                    nv = rng.choice(SINGLE_VALS)
                elif r2 < 0.94:
                    nv = rng.choice(DIGRAPHS)
                else:
                    nv = ""
                if nv == old:
                    continue
                mapping[idx] = nv
                ns = score_key(mapping)
                if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                    cur = ns
                    if ns > best:
                        best = ns
                        best_map = mapping[:]
                else:
                    mapping[idx] = old
            else:
                i = rng.randrange(n_sym)
                j = rng.randrange(n_sym)
                if i == j or mapping[i] == mapping[j]:
                    continue
                mapping[i], mapping[j] = mapping[j], mapping[i]
                ns = score_key(mapping)
                if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                    cur = ns
                    if ns > best:
                        best = ns
                        best_map = mapping[:]
                else:
                    mapping[i], mapping[j] = mapping[j], mapping[i]
        return best, best_map

    global_best = (-1e9, None)
    for trial in range(20):
        sc, mp = run_sa(seed=235300 + trial, steps=80000)
        if sc > global_best[0]:
            global_best = (sc, mp)
        print(f"Trial {trial:2d}: L01-L11 score={sc:.4f} (best={global_best[0]:.4f})", flush=True)

    sc, mp = global_best
    out_path = HERE / "key_v2_L01_L11_only.tsv"
    lines = [
        "# Pure L01-L11-only ciphertext-only key refit for medici1460_2353 (ASF MAP CXIX 126)",
        f"# Generated deterministically by refit_L01_L11.py (20 SA trials x 80,000 steps; best L01-L11 score = {sc:.4f})",
        "# Zero access to L12-L19 or key.tsv; only symbols with count >= 2 in L01-L11 (44 symbols) are fitted.",
        "code\tvalue\tcount_L01_L11",
    ]
    for sym, val in zip(active_syms, mp):
        lines.append(f"{sym}\t{val}\t{counts[sym]}")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    kdict = dict(zip(active_syms, mp))
    dec = "".join(kdict[t] if t in kdict else f"[{t}]" for t in l1_11)
    print(f"\nWrote {out_path} ({len(active_syms)} entries) in {time.time() - t0_wall:.1f}s")
    print("L01-L11 decoded preview (L12-L19 untouched):")
    for i in range(0, len(dec), 80):
        print(" ", dec[i : i + 80])


if __name__ == "__main__":
    main()
