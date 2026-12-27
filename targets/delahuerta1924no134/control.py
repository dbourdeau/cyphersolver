#!/usr/bin/env python3
"""Non-circular 5,000-trial statistical control for delahuerta1924no134 (Catalogue 11463).

Scores the recovered 3x10 homophonic coordinate key on the 100-token ciphertext
using a Spanish 4-gram log-probability model built strictly from the repository's
shared Spanish lexicon (lang/lexicons/es.json.gz) — zero target-specific words.

Compares against:
  1. 5,000 random 10-column permutations of the same 3x10 table structure.
  2. 5,000 random 22-symbol bijective assignments on the row-collapsed token stream.
"""
import gzip
import json
import math
import random
import re
import statistics
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_spanish_lexicon(repo_root: Path) -> dict:
    lex_path = repo_root / "lang" / "lexicons" / "es.json.gz"
    if lex_path.exists():
        with gzip.open(lex_path, "rt", encoding="utf-8") as f:
            return json.load(f)
    # Fallback for sparse/blobless clones where lang/lexicons/es.json.gz is in git
    raw = subprocess.check_output(
        ["git", "-C", str(repo_root), "show", "origin/main:lang/lexicons/es.json.gz"]
    )
    return json.loads(gzip.decompress(raw).decode("utf-8"))


def build_4gram_model(lex: dict):
    tr = str.maketrans("ÁÉÍÓÚÜÑ", "AEIOUUN")
    counts = {}
    total = 0.0
    for w, freq in lex.items():
        if not isinstance(w, str):
            continue
        wt = float(freq) if isinstance(freq, (int, float)) else 1.0
        s = re.sub(r"[^A-Z]", "", w.upper().translate(tr))
        if len(s) < 4:
            continue
        w_eff = math.log1p(max(1.0, wt))
        for i in range(len(s) - 3):
            g = s[i : i + 4]
            counts[g] = counts.get(g, 0.0) + w_eff
            total += w_eff
    floor = math.log(0.01 / max(1.0, total))
    logp = {g: math.log(c / total) for g, c in counts.items()}
    return logp, floor


def score_text(letters: str, logp: dict, floor: float) -> float:
    n = len(letters)
    if n < 4:
        return floor
    tot = 0.0
    for i in range(n - 3):
        tot += logp.get(letters[i : i + 4], floor)
    return tot / (n - 3)


def decode_with_col_perm(tokens, col_order):
    row0 = "ABCDEFGHIJ"
    row1 = "KLMNOPQRST"
    # Slot indices for U, V, X, Z in row 2 match slots 0, 2, 3, 5 of col_order
    slot_to_r2 = {0: "U", 2: "V", 3: "X", 5: "Z"}
    mp = {}
    for idx, col in enumerate(col_order):
        for p in ("3", "9"):
            mp[f"{p}{col}"] = row0[idx]
        for p in ("1", "8"):
            mp[f"{p}{col}"] = row1[idx]
        if idx in slot_to_r2:
            for p in ("2", "7"):
                mp[f"{p}{col}"] = slot_to_r2[idx]
    return "".join(mp[t] for t in tokens if t in mp)


def main():
    # Find repo root containing lang/ or .git
    repo_root = HERE.parent.parent
    if not (repo_root / "lang").exists() and not (repo_root / ".git").exists():
        # Allow passing repo root via env or default CWD
        repo_root = Path.cwd()
    lex = load_spanish_lexicon(repo_root)
    logp, floor = build_4gram_model(lex)

    tokens = (HERE / "ciphertext.txt").read_text(encoding="utf-8").split()
    key_obj = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    real_col_order = key_obj["column_order_digits"]

    real_letters = decode_with_col_perm(tokens, real_col_order)
    real_score = score_text(real_letters, logp, floor)

    rng = random.Random(20261225)
    n_trials = 5000

    # Control 1: 5,000 random 10-column permutations of the exact 3x10 table
    c1_scores = []
    c1_ge = 0
    cols = list(range(10))
    for _ in range(n_trials):
        rng.shuffle(cols)
        s = score_text(decode_with_col_perm(tokens, cols), logp, floor)
        c1_scores.append(s)
        if s >= real_score:
            c1_ge += 1
    c1_mean = statistics.mean(c1_scores)
    c1_sd = statistics.stdev(c1_scores)
    c1_z = (real_score - c1_mean) / c1_sd

    # Control 2: 5,000 random 22-symbol bijective assignments on the row-collapsed stream
    rmap = {"3": 0, "9": 0, "1": 1, "8": 1, "2": 2, "7": 2}
    collapsed = [(rmap[t[0]], int(t[1])) for t in tokens if t[0] in rmap and t != "22"]
    syms = sorted(set(collapsed))
    alpha = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    c2_scores = []
    c2_ge = 0
    for _ in range(n_trials):
        rng.shuffle(alpha)
        mp = {sym: alpha[i] for i, sym in enumerate(syms)}
        s = score_text("".join(mp[x] for x in collapsed), logp, floor)
        c2_scores.append(s)
        if s >= real_score:
            c2_ge += 1
    c2_mean = statistics.mean(c2_scores)
    c2_sd = statistics.stdev(c2_scores)
    c2_z = (real_score - c2_mean) / c2_sd

    res = {
        "n_trials": n_trials,
        "real_letters_len": len(real_letters),
        "real_score": round(real_score, 6),
        "control_3x10_col_perm": {
            "mean": round(c1_mean, 6),
            "sd": round(c1_sd, 6),
            "max": round(max(c1_scores), 6),
            "z": round(c1_z, 2),
            "ge": c1_ge,
            "p": round((c1_ge + 1) / (n_trials + 1), 6),
        },
        "control_random_bijection": {
            "mean": round(c2_mean, 6),
            "sd": round(c2_sd, 6),
            "max": round(max(c2_scores), 6),
            "z": round(c2_z, 2),
            "ge": c2_ge,
            "p": round((c2_ge + 1) / (n_trials + 1), 6),
        },
    }
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
