#!/usr/bin/env python3
"""Deterministic Tokenization (`token_streams.tsv`) & Reproducible Matched Synthetic Controls for `silva1759`.

Usage:
  python reproduce_controls.py --build-streams     # derive token_streams.tsv from diplomatic_rows.tsv
  python reproduce_controls.py --verify            # verify token_streams.tsv matches diplomatic_rows.tsv
  python reproduce_controls.py --full              # run full 20 PT + 20 LA matched controls on all streams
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
    """Locate repo lang/ directory portably without hardcoded OS paths."""
    candidates: list[pathlib.Path] = []
    if explicit:
        candidates.append(pathlib.Path(explicit))
    env_root = os.environ.get("CYPHERSOLVER_ROOT")
    if env_root:
        candidates.append(pathlib.Path(env_root))
    for parent in HERE.resolve().parents:
        candidates.append(parent)
        candidates.append(parent / "scratch_repo_mirror")
    for c in candidates:
        if (c / "lang" / "lm.py").is_file():
            return c
    raise RuntimeError("Could not locate repo lang/ directory; pass --lang-root PATH or set CYPHERSOLVER_ROOT.")


def derive_streams(rows_path: pathlib.Path) -> tuple[dict[str, list[str]], list[str]]:
    """Deterministically derive all 4 streams from diplomatic_rows.tsv (29 main lines, right_catchword != 'none')."""
    plain_149: list[str] = []
    decomposed_207: list[str] = []
    nz_digits_143: list[str] = []
    tsv_lines = ["stream_name\ttoken_index\tline_id\tsection\tsource_field\ttoken"]

    rows = []
    for ln in rows_path.read_text(encoding="utf-8").splitlines()[1:]:
        if ln.strip():
            p = ln.split("\t")
            if p[7] != "none":  # 29 main lines
                rows.append({"id": p[2], "sec": p[1], "nz": p[5], "cover": p[6]})

    # 1. Plain whitespace split of nonzero_digits + latin_cover_tokens (149 tokens / 89 types)
    idx = 0
    for r in rows:
        for field, col in (("nonzero_digits", r["nz"]), ("latin_cover_tokens", r["cover"])):
            if col != "none":
                for tok in col.split():
                    idx += 1
                    plain_149.append(tok)
                    tsv_lines.append(f"plain_149\t{idx}\t{r['id']}\t{r['sec']}\t{field}\t{tok}")

    # 2. Decomposed atomic stream: split multi-digit groups in nonzero_digits into single digits [1-9]
    #    + whitespace tokens of latin_cover_tokens (already split around infixes, e.g. tant [5] um)
    idx = 0
    for r in rows:
        if r["nz"] != "none":
            for g in r["nz"].split():
                for d in re.findall(r"[1-9]", g):
                    idx += 1
                    decomposed_207.append(d)
                    tsv_lines.append(f"decomposed_207\t{idx}\t{r['id']}\t{r['sec']}\tnonzero_digits\t{d}")
        if r["cover"] != "none":
            for tok in r["cover"].split():
                idx += 1
                decomposed_207.append(tok)
                tsv_lines.append(f"decomposed_207\t{idx}\t{r['id']}\t{r['sec']}\tlatin_cover_tokens\t{tok}")

    # 3. Non-zero digits stream (143 full, 84 train)
    idx = 0
    for r in rows:
        if r["nz"] != "none":
            for g in r["nz"].split():
                for d in re.findall(r"[1-9]", g):
                    idx += 1
                    nz_digits_143.append(d)
                    tsv_lines.append(f"nz_digits_143\t{idx}\t{r['id']}\t{r['sec']}\tnonzero_digits\t{d}")

    nz_train_84 = nz_digits_143[:84]
    for i, d in enumerate(nz_train_84, 1):
        tsv_lines.append(f"nz_digits_train_84\t{i}\ttrain\ttrain\tnonzero_digits\t{d}")

    streams = {
        "plain_149": plain_149,
        "decomposed_207": decomposed_207,
        "nz_digits_143": nz_digits_143,
        "nz_digits_train_84": nz_train_84,
    }
    return streams, tsv_lines


def score_text(m, s: str) -> float:
    x = m.encode(s)
    if len(x) < 4:
        return -10.0
    return float(m.score_idx(x)) / (len(x) - 3)


def anneal_sub(m, seq: list[str], alphabet: str, iters: int = 1800, seed: int = 1, bijective: bool = False) -> tuple[float, dict[str, str]]:
    rng = random.Random(seed)
    freq_t = [t for t, _ in collections.Counter(seq).most_common()]
    types = sorted(set(seq))
    active_set = set(types)
    if bijective and len(freq_t) <= len(alphabet):
        # Full-alphabet permutation: inactive slots allow any letter in alphabet to swap in or out.
        all_slots = freq_t + [f"__unused_{j}" for j in range(len(alphabet) - len(freq_t))]
        key = dict(zip(all_slots, alphabet))
    elif bijective:
        all_slots = types
        pool = list(alphabet[:max(len(types), len(alphabet))])
        key = {t: pool[i % len(pool)] for i, t in enumerate(freq_t)}
    else:
        all_slots = types
        key = {t: alphabet[i % len(alphabet)] for i, t in enumerate(freq_t)}
    cur = score_text(m, "".join(key[t] for t in seq))
    best, best_k = cur, dict(key)
    for i in range(iters):
        T = 0.5 * (1.0 - i / iters) + 1e-3
        k2 = dict(key)
        if bijective:
            a, b = rng.sample(all_slots, 2)
            while a not in active_set and b not in active_set:
                a, b = rng.sample(all_slots, 2)
            k2[a], k2[b] = k2[b], k2[a]
        elif rng.random() < 0.55 and len(types) >= 2:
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


def enc_9sym(pt: str) -> list[str]:
    return [str((ord(c) - 97) % 9 + 1) for c in pt]


def enc_mono(pt: str, seed: int) -> list[str]:
    rng = random.Random(seed)
    alpha = sorted(set(pt))
    perm = alpha[:]
    rng.shuffle(perm)
    mp = dict(zip(alpha, perm))
    return [mp[c] for c in pt]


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


def run_benchmark(streams: dict[str, list[str]], lang_root: pathlib.Path, n_passages: int = 20, n_shuf: int = 20, iters: int = 1800) -> dict:
    sys.path.insert(0, str(lang_root))
    from lang import corpora, lm  # noqa: E402

    models = {
        "pt-modern": (lm.load("pt-modern", order=4, spaces=False), "pt-gutenberg", "modern"),
        "la-letters": (lm.load("la-letters", order=4, spaces=False), "la-latlib-letters", "latin"),
    }
    summary = {
        "stream_counts": {k: {"tokens": len(v), "types": len(set(v)), "tok_per_type": round(len(v) / len(set(v)), 2)} for k, v in streams.items()},
        "alphabets": {},
        "experiments": {},
    }

    for mid, (m, src_id, norm_s) in models.items():
        raw = corpora.text([src_id])
        clean = lm.norm(raw, norm_s, spaces=False)
        # Full corpus-derived alphabet (includes j, y, etc.) ordered by descending frequency
        corpus_alpha = "".join(c for c, _ in collections.Counter(clean).most_common())
        summary["alphabets"][mid] = corpus_alpha
        exp = {}

        for sname in ("plain_149", "decomposed_207", "nz_digits_143", "nz_digits_train_84"):
            seq = streams[sname]
            L = len(seq)
            K = len(set(seq))
            real_sc, _ = max((anneal_sub(m, seq, corpus_alpha, iters=iters, seed=s) for s in (1, 2)), key=lambda x: x[0])
            sh_scores = []
            rng = random.Random(100)
            for k in range(n_shuf):
                sh = seq[:]
                rng.shuffle(sh)
                sh_scores.append(anneal_sub(m, sh, corpus_alpha, iters=iters, seed=500 + k)[0])
            sh_mean = statistics.mean(sh_scores)
            sh_sd = statistics.stdev(sh_scores) if len(sh_scores) > 1 else 0.0
            z = round((real_sc - sh_mean) / sh_sd, 2) if sh_sd > 1e-9 else 0.0

            step = max(L + 50, (len(clean) - L - 100) // (n_passages + 2))
            prng = random.Random(42)
            passages = [clean[50 + i * step + prng.randint(0, 40):][:L] for i in range(n_passages)]

            mono_accs = []
            for idx, pt in enumerate(passages):
                ct = enc_mono(pt, seed=100 + idx)
                _, km = anneal_sub(m, ct, corpus_alpha, iters=iters, seed=20 + idx, bijective=True)
                mono_accs.append(sum(1 for a, b in zip(pt, (km[c] for c in ct)) if a == b) / L)

            entry = {
                "real_score": round(real_sc, 3),
                "shuffled_mean": round(sh_mean, 3),
                "shuffled_max": round(max(sh_scores), 3),
                "z_vs_shuffled": z,
                "synth_mono_1to1": acc_stats(mono_accs),
            }
            if sname in ("plain_149", "decomposed_207"):
                hom_accs = []
                for idx, pt in enumerate(passages):
                    ct = enc_homophonic(pt, K, seed=300 + idx)
                    _, km = anneal_sub(m, ct, corpus_alpha, iters=iters, seed=30 + idx)
                    hom_accs.append(sum(1 for a, b in zip(pt, (km[c] for c in ct)) if a == b) / L)
                entry[f"synth_homophonic_K{K}"] = acc_stats(hom_accs)
            else:
                c9_accs = []
                for idx, pt in enumerate(passages):
                    ct = enc_9sym(pt)
                    _, km = anneal_sub(m, ct, corpus_alpha, iters=iters, seed=10 + idx)
                    c9_accs.append(sum(1 for a, b in zip(pt, (km[c] for c in ct)) if a == b) / L)
                entry["synth_9sym_compressed"] = acc_stats(c9_accs)
            exp[sname] = entry
        summary["experiments"][mid] = exp
    return summary


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--build-streams", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--lang-root", default=None)
    ap.add_argument("--out-json", default=None)
    args = ap.parse_args()

    rows_path = HERE / "diplomatic_rows.tsv"
    streams_path = HERE / "token_streams.tsv"
    streams, tsv_lines = derive_streams(rows_path)
    assert len(streams["plain_149"]) == 149 and len(set(streams["plain_149"])) == 89
    assert len(streams["decomposed_207"]) == 207 and len(set(streams["decomposed_207"])) == 61
    assert len(streams["nz_digits_143"]) == 143 and len(set(streams["nz_digits_143"])) == 9
    assert len(streams["nz_digits_train_84"]) == 84

    if args.build_streams:
        streams_path.write_text("\n".join(tsv_lines) + "\n", encoding="utf-8", newline="\n")
        print(f"Wrote {streams_path.name}: plain_149 (149/89), decomposed_207 (207/61), nz_digits_143 (143/9), nz_digits_train_84 (84/9).")
        return 0

    if args.verify:
        expected = "\n".join(tsv_lines) + "\n"
        assert streams_path.is_file(), "Missing token_streams.tsv"
        assert streams_path.read_text(encoding="utf-8") == expected, "token_streams.tsv does not match diplomatic_rows.tsv!"
        print("[PASS] token_streams.tsv deterministically matches diplomatic_rows.tsv (149/89, 207/61, 143/9, 84/9).")
        return 0

    if args.full:
        lang_root = find_lang_root(args.lang_root)
        res = run_benchmark(streams, lang_root, n_passages=20, n_shuf=20, iters=1800)
        # Round-30 review: no default file under the repository's data/ folder; print unless --out-json is given.
        if not args.out_json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
            return 0
        out_p = pathlib.Path(args.out_json)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"Wrote {out_p} (alphabets: {res['alphabets']})")
        return 0

    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
