#!/usr/bin/env python3
"""Reproducible 1915 Sibling Key-Identity Proof, Structural Diagnostics & Matched German Controls for `thun1904`.

Usage:
  python reproduce_controls.py --verify            # verify deterministic parsing of transcription.txt & sibling_1915.txt
  python reproduce_controls.py --sibling-stats     # exact hypergeometric + 100,000-trial seeded MC bigram proof
  python reproduce_controls.py --train             # Training-only (Lines 1-5, N=43) diagnostics & matched controls
  python reproduce_controls.py --full              # Full-telegram (Lines 1-7, N=52) diagnostics & matched controls

Zero disk writes by default (prints JSON to stdout; pass --out-json PATH to save).
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import os
import pathlib
import random
import re
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent


def find_lang_root(explicit: str | None = None) -> pathlib.Path:
    """Locate repository lang/ directory portably without hardcoded OS paths."""
    candidates: list[pathlib.Path] = []
    if explicit:
        candidates.append(pathlib.Path(explicit))
    env_root = os.environ.get("CYPHERSOLVER_ROOT")
    if env_root:
        candidates.append(pathlib.Path(env_root))
    for parent in HERE.resolve().parents:
        candidates.append(parent)
        candidates.append(parent / "work" / "repo_mirror")
        candidates.append(parent / "scratch_repo_mirror")
    for c in candidates:
        if (c / "lang" / "lm.py").is_file():
            return c
    raise RuntimeError("Could not locate repo lang/ directory; pass --lang-root PATH or set CYPHERSOLVER_ROOT.")


def parse_transcription(path: pathlib.Path, max_lines: int | None = None) -> tuple[list[str], list[str], list[str]]:
    """Parse a diplomatic transcription file (CRLF-safe) -> (triplets, raw_tokens_with_breaks, clear_words)."""
    triplets: list[str] = []
    raw_with_breaks: list[str] = []
    clear_words: list[str] = []
    cipher_lines = [
        ln.strip()
        for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    if max_lines is not None:
        cipher_lines = cipher_lines[:max_lines]
    for ln in cipher_lines:
        for tok in ln.split():
            if re.fullmatch(r"\d{3}", tok):
                triplets.append(tok)
                raw_with_breaks.append(tok)
            elif tok.startswith("{") and tok.endswith("}"):
                clear_words.append(tok[1:-1])
                raw_with_breaks.append("|")
    return triplets, raw_with_breaks, clear_words


def split_runs(raw_with_breaks: list[str]) -> list[list[str]]:
    """Split token stream strictly on clear-word breaks ('|') into uninterrupted cipher runs."""
    runs: list[list[str]] = []
    cur: list[str] = []
    for tok in raw_with_breaks:
        if tok == "|":
            if cur:
                runs.append(cur)
                cur = []
        else:
            cur.append(tok)
    if cur:
        runs.append(cur)
    return runs


def contiguous_pairs(runs: list[list[str]]) -> tuple[int, set[tuple[str, str]]]:
    """Return (total_pair_positions, distinct_ordered_pairs) strictly within uninterrupted runs."""
    total = 0
    distinct: set[tuple[str, str]] = set()
    for r in runs:
        for i in range(len(r) - 1):
            total += 1
            distinct.add((r[i], r[i + 1]))
    return total, distinct


def hypergeom_ge(k: int, pop: int, succ: int, draws: int) -> float:
    """Exact P(X >= k) for X ~ Hypergeometric(pop, succ, draws) using stdlib math.comb."""
    denom = math.comb(pop, draws)
    num = sum(
        math.comb(succ, j) * math.comb(pop - succ, draws - j)
        for j in range(k, min(succ, draws) + 1)
    )
    return num / denom


def compute_sibling_overlap(
    triplets_1904: list[str],
    raw_1904: list[str],
    triplets_1915: list[str],
    mc_trials: int = 100_000,
    seed: int = 20261216,
) -> dict:
    """Exact unigram hypergeometric test + seeded Monte Carlo contiguous-bigram tests (unconditional & conditional)."""
    s04 = set(triplets_1904)
    s15 = set(triplets_1915)
    shared = sorted(s04 & s15)
    p04_positions = sum(1 for t in triplets_1904 if t in s15)

    runs_04 = split_runs(raw_1904)
    run_lens_04 = [len(r) for r in runs_04]
    n_pair_pos_04, pairs_04 = contiguous_pairs(runs_04)
    n_pair_pos_15, pairs_15 = contiguous_pairs([triplets_1915])
    shared_pairs = sorted(pairs_04 & pairs_15)
    k_pairs = len(shared_pairs)

    p_hyper = hypergeom_ge(len(shared), 1000, len(s15), len(s04))

    res: dict = {
        "n_1904": len(triplets_1904),
        "v_1904": len(s04),
        "run_lengths_1904": run_lens_04,
        "contiguous_pair_positions_1904": n_pair_pos_04,
        "distinct_contiguous_pairs_1904": len(pairs_04),
        "n_1915": len(triplets_1915),
        "v_1915": len(s15),
        "contiguous_pair_positions_1915": n_pair_pos_15,
        "distinct_contiguous_pairs_1915": len(pairs_15),
        "shared_distinct_count": len(shared),
        "shared_distinct": shared,
        "shared_positions_in_1904": p04_positions,
        "hypergeom_p_distinct_1000": float(f"{p_hyper:.3e}"),
        "shared_contiguous_pairs_count": k_pairs,
        "shared_contiguous_pairs": [f"{a} {b}" for a, b in shared_pairs],
    }

    if mc_trials > 0:
        rng = random.Random(seed)
        # Precompute contiguous index boundaries for 1904 run structure
        starts_04 = []
        pos = 0
        for rl in run_lens_04:
            starts_04.append((pos, pos + rl))
            pos += rl
        n04 = len(triplets_1904)
        n15 = len(triplets_1915)

        # (a) Unconditional MC: uniform 000..999 sequences with exact run structures
        uncond_hits = 0
        for _ in range(mc_trials):
            seq15 = [rng.randrange(1000) for _ in range(n15)]
            p15 = {seq15[i] * 1000 + seq15[i + 1] for i in range(n15 - 1)}
            seq04 = [rng.randrange(1000) for _ in range(n04)]
            matched = set()
            for a, b in starts_04:
                for i in range(a, b - 1):
                    code = seq04[i] * 1000 + seq04[i + 1]
                    if code in p15:
                        matched.add(code)
            if len(matched) >= k_pairs:
                uncond_hits += 1

        # (b) Conditional MC: random permutations of exact 1904 & 1915 token multisets (fixing 8 shared distinct types)
        vocab = {t: idx for idx, t in enumerate(sorted(s04 | s15))}
        m04 = [vocab[t] for t in triplets_1904]
        m15 = [vocab[t] for t in triplets_1915]
        cond_hits = 0
        for _ in range(mc_trials):
            rng.shuffle(m15)
            p15 = {m15[i] * 100 + m15[i + 1] for i in range(n15 - 1)}
            rng.shuffle(m04)
            matched = set()
            for a, b in starts_04:
                for i in range(a, b - 1):
                    code = m04[i] * 100 + m04[i + 1]
                    if code in p15:
                        matched.add(code)
            if len(matched) >= k_pairs:
                cond_hits += 1

        res["mc_trials"] = mc_trials
        res["mc_seed"] = seed
        res["mc_unconditional_hits_ge2"] = uncond_hits
        res["mc_unconditional_p_pairs_ge2"] = round((uncond_hits + 1) / (mc_trials + 1), 6)
        res["mc_conditional_hits_ge2_given_shared8"] = cond_hits
        res["mc_conditional_p_pairs_ge2_given_shared8"] = round((cond_hits + 1) / (mc_trials + 1), 6)

    return res


def ic(seq: list[str]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = collections.Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def derive_streams(triplets: list[str], raw_with_breaks: list[str]) -> dict[str, list[str]]:
    runs = ["".join(r) for r in split_runs(raw_with_breaks)]
    cont_pairs = [r[i:i + 2] for r in runs for i in range(0, len(r) - 1, 2)]
    return {
        "triplets": triplets,
        "P12": [t[:2] for t in triplets],
        "P23": [t[1:] for t in triplets],
        "P13": [t[0] + t[2] for t in triplets],
        "cont_2digit": cont_pairs,
        "d1": [t[0] for t in triplets],
        "d2": [t[1] for t in triplets],
        "d3": [t[2] for t in triplets],
    }


def score_text(m, s: str) -> float:
    x = m.encode(s)
    if len(x) < 4:
        return -10.0
    return float(m.score_idx(x)) / (len(x) - 3)


def anneal_sub(
    m,
    seq: list[str],
    alphabet: str,
    iters: int = 1200,
    seed: int = 1,
) -> tuple[float, dict[str, str]]:
    rng = random.Random(seed)
    freq_t = [t for t, _ in collections.Counter(seq).most_common()]
    types = sorted(set(seq))
    key = {t: alphabet[i % len(alphabet)] for i, t in enumerate(freq_t)}
    cur = score_text(m, "".join(key[t] for t in seq))
    best, best_k = cur, dict(key)
    for i in range(iters):
        T = 0.5 * (1.0 - i / iters) + 1e-3
        k2 = dict(key)
        if rng.random() < 0.55 and len(types) >= 2:
            a, b = rng.sample(types, 2)
            k2[a], k2[b] = k2[b], k2[a]
        else:
            k2[rng.choice(types)] = rng.choice(alphabet)
        sc = score_text(m, "".join(k2[t] for t in seq))
        if sc >= cur or rng.random() < math.exp((sc - cur) / T * 20):
            key, cur = k2, sc
            if sc > best:
                best, best_k = sc, dict(k2)
    return best, {t: best_k[t] for t in freq_t}


def anneal_best(m, seq: list[str], alphabet: str, iters: int, restarts: int, seed_base: int) -> tuple[float, dict[str, str]]:
    """Run identical multi-restart annealing budget across real text, shuffled controls, and synthetic controls."""
    return max(
        (anneal_sub(m, seq, alphabet, iters=iters, seed=seed_base + r) for r in range(restarts)),
        key=lambda x: x[0],
    )


def enc_homophonic(pt: str, target_k: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    counts = collections.Counter(pt)
    letters = [c for c, _ in counts.most_common()]
    alloc = {c: 1 for c in letters}
    extra = max(0, target_k - len(letters))
    idx = 0
    while extra > 0 and letters:
        alloc[letters[idx % min(len(letters), 10)]] += 1
        idx += 1
        extra -= 1
    pools = {}
    sid = 0
    for c in letters:
        pools[c] = [f"S{sid + j}" for j in range(alloc[c])]
        sid += alloc[c]
    return [rng.choice(pools[c]) for c in pt]


def enc_10bucket(pt: str) -> list[str]:
    return [str((ord(c) - 97) % 10) for c in pt]


def acc_stats(accs: list[float]) -> dict:
    ge80 = sum(1 for a in accs if a >= 0.80)
    return {
        "n": len(accs),
        "pass_ge80": f"{ge80}/{len(accs)}",
        "pass_ge80_rate": round(ge80 / max(1, len(accs)), 3),
        "mean": round(statistics.mean(accs), 3),
        "median": round(statistics.median(accs), 3),
        "min": round(min(accs), 3),
        "max": round(max(accs), 3),
    }


def test_deterministic_2digit(m, seq: list[str]) -> dict:
    """Family A/B deterministic 2-digit checks: shifted/affine 00..99 mod 26 & Gronsfeld date keys."""
    nums = [int(x) for x in seq]
    best_sc, best_desc = -99.0, ""
    for a in (1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25):
        for b in range(26):
            pt = "".join(chr(97 + (a * n + b) % 26) for n in nums)
            sc = score_text(m, pt)
            if sc > best_sc:
                best_sc, best_desc = sc, f"affine({a}*n+{b})%26"
    for gkey_name, gkey in (("07071904", [0, 7, 0, 7, 1, 9, 0, 4]), ("7704", [7, 7, 0, 4]), ("1904", [1, 9, 0, 4])):
        shifted = [(nums[i] - gkey[i % len(gkey)]) % 26 for i in range(len(nums))]
        pt = "".join(chr(97 + v) for v in shifted)
        sc = score_text(m, pt)
        if sc > best_sc:
            best_sc, best_desc = sc, f"gronsfeld_{gkey_name}"
    return {"best_score": round(best_sc, 3), "best_rule": best_desc}


def run_suite(
    triplets: list[str],
    raw_with_breaks: list[str],
    triplets_1915: list[str],
    lang_root: pathlib.Path,
    mode_name: str,
    n_passages: int = 20,
    n_shuf: int = 20,
    restarts: int = 2,
    iters: int = 1200,
) -> dict:
    sys.path.insert(0, str(lang_root))
    from lang import corpora, lm  # noqa: E402

    m = lm.load("de-modern", order=4, spaces=False)
    raw_de = corpora.text(["de-gutenberg"])
    clean_de = lm.norm(raw_de, "modern", spaces=False)
    corpus_alpha = "".join(c for c, _ in collections.Counter(clean_de).most_common())

    streams = derive_streams(triplets, raw_with_breaks)
    summary = {
        "mode": mode_name,
        "model": "de-modern",
        "corpus": "de-gutenberg (lm.norm modern, spaces=False)",
        "restarts": restarts,
        "iters": iters,
        "alphabet": corpus_alpha,
        "sibling_1915_overlap": compute_sibling_overlap(triplets, raw_with_breaks, triplets_1915),
        "stream_stats": {
            k: {"N": len(v), "V": len(set(v)), "N_over_V": round(len(v) / len(set(v)), 3), "IC": ic(v)}
            for k, v in streams.items()
        },
        "experiments": {},
    }

    for sname in ("triplets", "P12", "P23", "P13", "cont_2digit", "d1"):
        seq = streams[sname]
        L = len(seq)
        K = len(set(seq))
        real_sc, _ = anneal_best(m, seq, corpus_alpha, iters=iters, restarts=restarts, seed_base=1)

        sh_scores = []
        rng = random.Random(100)
        for k in range(n_shuf):
            sh = seq[:]
            rng.shuffle(sh)
            sh_scores.append(anneal_best(m, sh, corpus_alpha, iters=iters, restarts=restarts, seed_base=500 + k * 10)[0])
        sh_mean = statistics.mean(sh_scores)
        sh_sd = statistics.stdev(sh_scores) if len(sh_scores) > 1 else 0.0
        z = round((real_sc - sh_mean) / sh_sd, 2) if sh_sd > 1e-9 else 0.0

        step = max(L + 50, (len(clean_de) - L - 100) // (n_passages + 2))
        prng = random.Random(42)
        passages = [clean_de[50 + i * step + prng.randint(0, 40):][:L] for i in range(n_passages)]

        entry: dict = {
            "N": L,
            "V": K,
            "real_score": round(real_sc, 3),
            "shuffled_mean": round(sh_mean, 3),
            "shuffled_max": round(max(sh_scores), 3),
            "z_vs_shuffled": z,
        }
        if sname in ("P12", "P23", "P13", "cont_2digit"):
            entry["deterministic_2digit"] = test_deterministic_2digit(m, seq)
        if sname == "d1":
            c10_accs = []
            for idx, pt in enumerate(passages):
                ct = enc_10bucket(pt)
                _, km = anneal_best(m, ct, corpus_alpha, iters=iters, restarts=restarts, seed_base=1000 + idx * 10)
                c10_accs.append(sum(1 for a, b in zip(pt, (km[c] for c in ct)) if a == b) / L)
            entry["synth_10bucket_compressed"] = acc_stats(c10_accs)
        else:
            hom_accs = []
            for idx, pt in enumerate(passages):
                ct = enc_homophonic(pt, K, seed=300 + idx)
                _, km = anneal_best(m, ct, corpus_alpha, iters=iters, restarts=restarts, seed_base=2000 + idx * 10)
                hom_accs.append(sum(1 for a, b in zip(pt, (km[c] for c in ct)) if a == b) / L)
            entry[f"synth_homophonic_K{K}"] = acc_stats(hom_accs)
        summary["experiments"][sname] = entry

    return summary


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--sibling-stats", action="store_true")
    ap.add_argument("--train", action="store_true")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--lang-root", default=None)
    ap.add_argument("--out-json", default=None)
    args = ap.parse_args()

    trans_p = HERE / "transcription.txt"
    sib_p = HERE / "sibling_1915.txt"
    triplets_full, raw_full, clear_full = parse_transcription(trans_p)
    triplets_1915, _, _ = parse_transcription(sib_p)
    assert len(triplets_full) == 52, f"Expected 52 triplets, got {len(triplets_full)}"
    assert len(set(triplets_full)) == 41, f"Expected 41 distinct triplets, got {len(set(triplets_full))}"
    assert clear_full == ["und", "morgens", "nach", "ersuche"], f"Unexpected clear words: {clear_full}"
    assert len(triplets_1915) == 28, f"Expected 28 sibling triplets, got {len(triplets_1915)}"
    assert len(set(triplets_1915)) == 24, f"Expected 24 distinct sibling triplets, got {len(set(triplets_1915))}"

    if args.verify:
        ov = compute_sibling_overlap(triplets_full, raw_full, triplets_1915, mc_trials=0)
        print(
            f"[PASS] transcription.txt (N=52, V=41, clear={clear_full}) and sibling_1915.txt (N=28, V=24) parsed deterministically; "
            f"1915 overlap={ov['shared_distinct_count']}/24 (p={ov['hypergeom_p_distinct_1000']:.3e}), "
            f"contiguous pairs={ov['shared_contiguous_pairs_count']} ({', '.join(ov['shared_contiguous_pairs'])})"
        )
        return 0

    if args.sibling_stats:
        t_tr, r_tr, _ = parse_transcription(trans_p, max_lines=5)
        out = {
            "train_lines_1_5": compute_sibling_overlap(t_tr, r_tr, triplets_1915),
            "full_lines_1_7": compute_sibling_overlap(triplets_full, raw_full, triplets_1915),
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0

    if args.train or args.full:
        lang_root = find_lang_root(args.lang_root)
        if args.train:
            t_tr, r_tr, _ = parse_transcription(trans_p, max_lines=5)
            res = run_suite(t_tr, r_tr, triplets_1915, lang_root, mode_name="train_lines_1_5")
        else:
            res = run_suite(triplets_full, raw_full, triplets_1915, lang_root, mode_name="full_lines_1_7")
        text = json.dumps(res, indent=2, ensure_ascii=False) + "\n"
        if args.out_json:
            out_p = pathlib.Path(args.out_json)
            out_p.parent.mkdir(parents=True, exist_ok=True)
            out_p.write_text(text, encoding="utf-8", newline="\n")
            print(f"Wrote {out_p}")
        else:
            print(text, end="")
        return 0

    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
