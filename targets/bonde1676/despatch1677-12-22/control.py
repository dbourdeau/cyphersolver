#!/usr/bin/env python3
"""Non-circular 5,000-trial shuffled-key Swedish trigram control for bonde1677dec22.

Uses strictly external Swedish word frequencies from lang/lexicons/sv.json.gz
(no target-specific words or key assumptions). Reports both:
  1. Primary control across all 2-digit/letter-code words in frozen KEY_v10.tsv.
  2. Strict pre-504L sensitivity check excluding code 144 (l->b in KEY_v10) and
     all 15 KEY_v10 word codes derived from 504L L01-L11 / Jan 1678 glosses.
"""
from pathlib import Path
import gzip
import json
import math
import os
import random
import subprocess
import sys
from collections import Counter

HERE = Path(__file__).resolve().parent
SEED = 16771222
TRIALS = 5000
V10_NEW_CODES = {
    "144", "358", "441", "266", "418", "443", "435", "431",
    "449", "476", "277", "436", "437", "302", "496", "349",
}


def load_sv_lexicon():
    if len(sys.argv) > 1 and Path(sys.argv[1]).exists():
        with gzip.open(sys.argv[1], "rt", encoding="utf-8") as fh:
            return json.load(fh)
    roots = [HERE, *HERE.parents]
    env_repo = os.environ.get("CYPHERSOLVER_REPO")
    if env_repo:
        roots.insert(0, Path(env_repo))
    for parent in roots:
        cand = parent / "lang" / "lexicons" / "sv.json.gz"
        if cand.exists():
            with gzip.open(cand, "rt", encoding="utf-8") as fh:
                return json.load(fh)
    for git_dir in [env_repo, str(HERE), os.getcwd()]:
        if not git_dir:
            continue
        try:
            raw = subprocess.check_output(
                ["git", "-C", str(git_dir), "show", "origin/main:lang/lexicons/sv.json.gz"],
                stderr=subprocess.DEVNULL,
            )
            return json.loads(gzip.decompress(raw).decode("utf-8"))
        except Exception:
            pass
    raise FileNotFoundError(
        "Could not locate lang/lexicons/sv.json.gz (run inside cyphersolver repo, "
        "set CYPHERSOLVER_REPO, or pass path as argv[1])"
    )


def build_trigram_model(lex):
    tri = Counter()
    total = 0.0
    for word, freq in lex.items():
        w = "".join(ch for ch in word.lower() if "a" <= ch <= "z" or ch in "åäö")
        if len(w) < 3:
            continue
        weight = math.log1p(max(1, int(freq)))
        padded = f"^{w}$"
        for i in range(len(padded) - 2):
            tri[padded[i:i+3]] += weight
            total += weight
    vocab = len(tri) + 1
    floor = math.log(0.5 / (total + 0.5 * vocab))
    scores = {k: math.log((v + 0.5) / (total + 0.5 * vocab)) for k, v in tri.items()}
    return scores, floor


def load_key():
    key = {}
    for line in (HERE / "../despatches/keys/KEY_v10.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = parts[1].strip()
    return key


def load_letter_words(key, exclude_codes=None):
    exclude_codes = exclude_codes or set()
    letter_codes = {
        k: v.lower()
        for k, v in key.items()
        if len(v) <= 2 and v.isalpha() and k not in exclude_codes
    }
    words = []
    for line in (HERE / "units.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        toks = line.split("\t")[2].split()
        if any(t in exclude_codes for t in toks):
            continue
        seq = [t for t in toks if t in letter_codes]
        if len(seq) >= 3:
            words.append(seq)
    return letter_codes, words


def run_control(words, letter_codes, tri_scores, floor, seed):
    obs = 0.0
    n_tri = 0
    for seq in words:
        w = "".join(letter_codes[t] for t in seq)
        padded = f"^{w}$"
        for i in range(len(padded) - 2):
            obs += tri_scores.get(padded[i:i+3], floor)
            n_tri += 1
    obs /= max(1, n_tri)

    used_codes = sorted({t for seq in words for t in seq})
    used_vals = [letter_codes[c] for c in used_codes]

    rng = random.Random(seed)
    null_scores = []
    ge_count = 0
    for _ in range(TRIALS):
        shuffled = used_vals[:]
        rng.shuffle(shuffled)
        perm_map = dict(zip(used_codes, shuffled))
        tot = 0.0
        nt = 0
        for seq in words:
            w = "".join(perm_map[t] for t in seq)
            padded = f"^{w}$"
            for i in range(len(padded) - 2):
                tot += tri_scores.get(padded[i:i+3], floor)
                nt += 1
        sc = tot / max(1, nt)
        null_scores.append(sc)
        if sc >= obs:
            ge_count += 1

    mean = sum(null_scores) / TRIALS
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / TRIALS)
    z = (obs - mean) / sd if sd > 0 else 0.0
    p_val = (ge_count + 1) / (TRIALS + 1)
    return {
        "seed": seed,
        "trials": TRIALS,
        "words_scored": len(words),
        "distinct_letter_codes": len(used_codes),
        "observed": round(obs, 6),
        "null_mean": round(mean, 6),
        "null_sd": round(sd, 6),
        "null_max": round(max(null_scores), 6),
        "z_score": round(z, 3),
        "ties_or_better": ge_count,
        "p_value": round(p_val, 6),
    }


def main():
    lex = load_sv_lexicon()
    tri_scores, floor = build_trigram_model(lex)
    key = load_key()

    lc_all, words_all = load_letter_words(key)
    primary = run_control(words_all, lc_all, tri_scores, floor, SEED)

    lc_v9, words_v9 = load_letter_words(key, exclude_codes=V10_NEW_CODES)
    strict_v9 = run_control(words_v9, lc_v9, tri_scores, floor, SEED + 1)

    res = {
        "metric": "mean Swedish character-trigram log-likelihood per trigram (lang/lexicons/sv.json.gz)",
        **primary,
        "strict_pre_504L_v9_only": strict_v9,
    }
    (HERE / "control_results.json").write_bytes(
        (json.dumps(res, indent=2) + "\n").encode("utf-8")
    )
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
