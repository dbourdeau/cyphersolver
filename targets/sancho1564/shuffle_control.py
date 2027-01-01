#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Reproducible 2,000-shuffle letters-only 4-gram control for targets/sancho1564.

Uses only the Python standard library (passes `python3 -I shuffle_control.py`).
Loads the pure single-letter mapping from key_verify.tsv, extracts mapped tokens
from transcription_f*.txt (ignoring line tags, '|', '/', and '?'), trains a
smoothed character 4-gram model from the repository's Golden Age Spanish corpora
(`../../lang/corpora/es-quijote.txt` and `../../lang/corpora/es-vasto-memorias.txt`
by default, or any custom --corpus file/directory), and compares the true key's
mean log-likelihood per character against 2,000 random permutations of the 24
cipher-symbol assignments.

Writes:
  - control_2000_f22r.json
  - control_2000_f22v.json
  - control_2000_f23r.json
  - control_2000_f25r.json
  - control_2000_all4.json
"""

import argparse
import hashlib
import json
import math
import random
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_CORPORA = [
    ROOT / ".." / ".." / "lang" / "corpora" / "es-quijote.txt",
    ROOT / ".." / ".." / "lang" / "corpora" / "es-vasto-memorias.txt",
]
ALPHABET = "abcdefghijklmnopqrstuvwxyz"
TRANSCRIPTIONS = [
    ("f22r", "transcription_f22r.txt"),
    ("f22v", "transcription_f22v.txt"),
    ("f23r", "transcription_f23r.txt"),
    ("f25r", "transcription_f25r.txt"),
]


def normalize_alpha(text: str, alphabet: str = ALPHABET) -> str:
    nfd = unicodedata.normalize("NFD", text.lower())
    allowed = set(alphabet)
    return "".join(ch for ch in nfd if ch in allowed)


def load_key(path: Path, alphabet: str = ALPHABET) -> dict[str, str]:
    allowed = set(alphabet)
    key: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        tok, plain = parts[0].strip(), parts[1].strip().lower()
        if tok == "cipher" and plain == "plain":
            continue
        if len(plain) == 1 and plain in allowed:
            key[tok] = plain
    return key


def extract_tokens(path: Path, key: dict[str, str]) -> list[str]:
    toks: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.startswith("L"):
            continue
        _, rest = raw.split(":", 1)
        for chunk in rest.split("|"):
            for t in chunk.strip().split():
                if t in key:
                    toks.append(t)
    return toks


def build_4gram_model(
    corpus_paths: list[Path], max_chars: int = 4_000_000, alphabet: str = ALPHABET
) -> tuple[dict[str, float], float, dict[str, float], int, list[str]]:
    chunks: list[str] = []
    names: list[str] = []
    total = 0
    for fp in corpus_paths:
        if not fp.exists():
            raise FileNotFoundError(f"Corpus file not found: {fp}")
        cleaned = normalize_alpha(fp.read_text(encoding="utf-8", errors="ignore"), alphabet)
        chunks.append(cleaned)
        names.append(fp.name)
        total += len(cleaned)
        if total >= max_chars:
            break
    corpus = "".join(chunks)[:max_chars]
    c4 = Counter(corpus[i : i + 4] for i in range(len(corpus) - 3))
    c3 = Counter(corpus[i : i + 3] for i in range(len(corpus) - 2))
    v_smooth = 0.1 * len(alphabet)
    # Precompute log-probabilities for fast deterministic scoring
    log_p4 = {g4: math.log((cnt + 0.1) / (c3[g4[:3]] + v_smooth)) for g4, cnt in c4.items()}
    log_p3_unseen = {g3: math.log(0.1 / (cnt + v_smooth)) for g3, cnt in c3.items()}
    default_log_p = math.log(0.1 / v_smooth)
    return log_p4, default_log_p, log_p3_unseen, len(corpus), names


def score_stream(
    s: str,
    log_p4: dict[str, float],
    default_log_p: float,
    log_p3_unseen: dict[str, float],
) -> float:
    n = len(s) - 3
    if n <= 0:
        return -1e9
    get4 = log_p4.get
    get3 = log_p3_unseen.get
    ll = 0.0
    for i in range(n):
        g4 = s[i : i + 4]
        val = get4(g4)
        if val is None:
            val = get3(g4[:3], default_log_p)
        ll += val
    return ll / n


def run_control(
    label: str,
    toks: list[str],
    input_name: str,
    input_sha256: str,
    key: dict[str, str],
    model: tuple[dict[str, float], float, dict[str, float], int, list[str]],
    trials: int,
    seed: int,
) -> dict:
    log_p4, default_log_p, log_p3_unseen, corpus_chars, corpus_names = model
    true_plain = "".join(key[t] for t in toks)
    true_ll = score_stream(true_plain, log_p4, default_log_p, log_p3_unseen)

    rng = random.Random(seed)
    keys_used = sorted(set(toks))
    vals_used = [key[k] for k in keys_used]
    null_scores: list[float] = []
    exceed = 0

    # Integer-indexed token stream makes permutation replay fast and exact
    tok_to_idx = {k: i for i, k in enumerate(keys_used)}
    idx_stream = [tok_to_idx[t] for t in toks]
    for _ in range(trials):
        perm = vals_used[:]
        rng.shuffle(perm)
        plain = "".join(perm[i] for i in idx_stream)
        sc = score_stream(plain, log_p4, default_log_p, log_p3_unseen)
        null_scores.append(sc)
        if sc >= true_ll:
            exceed += 1

    mean = sum(null_scores) / len(null_scores)
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / len(null_scores))
    z = (true_ll - mean) / sd if sd > 0 else 0.0

    return {
        "input": input_name,
        "input_sha256": input_sha256,
        "mode": "tokens",
        "total_tokens": len(toks),
        "letter_only_tokens": len(toks),
        "distinct_letter_symbols": len(keys_used),
        "corpus_chars": corpus_chars,
        "corpus_files": len(corpus_names),
        "corpus_sources": corpus_names,
        "trials": trials,
        "seed": seed,
        "true_ll_per_char": round(true_ll, 5),
        "null_mean": round(mean, 5),
        "null_sd": round(sd, 5),
        "null_max": round(max(null_scores), 5),
        "z_score": round(z, 3),
        "exceedances": exceed,
        "p_value_upper": round((exceed + 1) / (trials + 1), 6),
        "verdict": "PASS" if (exceed == 0 and z >= 5.0) else "CHECK",
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run 2,000-trial letters-only permuted-key 4-gram shuffle controls."
    )
    parser.add_argument(
        "--corpus",
        nargs="+",
        help="Optional custom Spanish .txt corpus file(s) or directory. "
        "Defaults to ../../lang/corpora/es-quijote.txt and es-vasto-memorias.txt.",
    )
    parser.add_argument("--trials", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20261230)
    parser.add_argument("--max-corpus-chars", type=int, default=4_000_000)
    args = parser.parse_args()

    if args.corpus:
        corpus_paths: list[Path] = []
        for entry in args.corpus:
            p = Path(entry)
            if p.is_dir():
                corpus_paths.extend(sorted(p.rglob("*.txt")))
            else:
                corpus_paths.append(p)
    else:
        corpus_paths = [p.resolve() for p in DEFAULT_CORPORA]

    key = load_key(ROOT / "key_verify.tsv")
    model = build_4gram_model(corpus_paths, args.max_corpus_chars)
    print(
        f"Loaded 4-gram model from {len(model[4])} corpus file(s) "
        f"({', '.join(model[4])}, {model[3]:,} chars) | trials={args.trials} | seed={args.seed}"
    )

    all_toks: list[str] = []
    all_hash_input = bytearray()
    for slug, fname in TRANSCRIPTIONS:
        fpath = ROOT / fname
        raw_bytes = fpath.read_bytes()
        all_hash_input.extend(raw_bytes)
        toks = extract_tokens(fpath, key)
        all_toks.extend(toks)
        sha = hashlib.sha256(raw_bytes).hexdigest()
        res = run_control(slug, toks, fname, sha, key, model, args.trials, args.seed)
        out_path = ROOT / f"control_2000_{slug}.json"
        out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        print(
            f"  {out_path.name:25s}: LL={res['true_ll_per_char']:.4f} "
            f"null={res['null_mean']:.4f}+/-{res['null_sd']:.4f} "
            f"z={res['z_score']:+.2f} exceed={res['exceedances']}/{res['trials']} "
            f"verdict={res['verdict']}"
        )

    all_sha = hashlib.sha256(bytes(all_hash_input)).hexdigest()
    res_all = run_control(
        "all4",
        all_toks,
        "transcription_f22r.txt+f22v+f23r+f25r",
        all_sha,
        key,
        model,
        args.trials,
        args.seed,
    )
    out_all = ROOT / "control_2000_all4.json"
    out_all.write_text(json.dumps(res_all, indent=2) + "\n", encoding="utf-8")
    print(
        f"  {out_all.name:25s}: LL={res_all['true_ll_per_char']:.4f} "
        f"null={res_all['null_mean']:.4f}+/-{res_all['null_sd']:.4f} "
        f"z={res_all['z_score']:+.2f} exceed={res_all['exceedances']}/{res_all['trials']} "
        f"verdict={res_all['verdict']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
