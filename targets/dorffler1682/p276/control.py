#!/usr/bin/env python3
"""Non-circular 5,000-trial shuffled-key German trigram control on dorffler1682oct04 (Cat. #1772).

Evaluates Simon Dörffler's original archival key (Riksarkivet Chifferklaver vol. 3, III:20)
against 5,000 random value permutations over the active code groups using the repository's
external German word-frequency lexicon (lang/lexicons/de.json.gz; zero hand-typed fallback).
"""
from pathlib import Path
import gzip
import json
import math
import os
import random
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
KEY_PATH = HERE / "../key.tsv"
TRANS_PATH = HERE / "transcription.txt"
OUT_PATH = HERE / "control_results.json"


def fold_de(s):
    s = s.lower()
    for a, b in [("ä", "a"), ("ö", "o"), ("ü", "u"), ("ß", "ss")]:
        s = s.replace(a, b)
    return s


def load_key(path):
    k = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2 and re.fullmatch(r"\d+", parts[0].strip()):
            k[parts[0].strip()] = parts[1].strip()
    return k


def load_german_lexicon():
    if len(sys.argv) > 1 and Path(sys.argv[1]).exists():
        with gzip.open(sys.argv[1], "rt", encoding="utf-8") as f:
            return json.load(f), "lang/lexicons/de.json.gz"
    roots = [HERE, *HERE.parents]
    env_repo = os.environ.get("CYPHERSOLVER_REPO")
    if env_repo:
        roots.insert(0, Path(env_repo))
    for parent in roots:
        p = parent / "lang" / "lexicons" / "de.json.gz"
        if p.exists():
            with gzip.open(p, "rt", encoding="utf-8") as f:
                return json.load(f), "lang/lexicons/de.json.gz"
    for git_dir in [env_repo, str(HERE), os.getcwd()]:
        if not git_dir:
            continue
        try:
            raw = subprocess.check_output(
                ["git", "-C", str(git_dir), "show", "origin/main:lang/lexicons/de.json.gz"],
                stderr=subprocess.DEVNULL,
            )
            return json.loads(gzip.decompress(raw).decode("utf-8")), "lang/lexicons/de.json.gz"
        except Exception:
            pass
    raise FileNotFoundError(
        "Could not locate lang/lexicons/de.json.gz (run inside cyphersolver repo, "
        "set CYPHERSOLVER_REPO, or pass path as argv[1])"
    )


def main():
    key_map = load_key(KEY_PATH)
    groups = []
    for line in TRANS_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        body = line.split(":", 1)[1] if ":" in line else line
        body = re.sub(r"\[[^\]]*\]", " ", body)
        groups.extend(re.findall(r"\b\d+\b", body))
    mapped = [g for g in groups if g in key_map]

    lex_data, lex_src = load_german_lexicon()
    counts = {}
    total = 0.0
    if isinstance(lex_data, dict):
        items = lex_data.items()
    else:
        items = ((w, 1) for w in lex_data)
    for w, freq in items:
        if not isinstance(w, str):
            continue
        w2 = "^" + re.sub(r"[^a-z]", "", fold_de(w)) + "$"
        if len(w2) < 4:
            continue
        wt = math.log1p(max(1, int(freq))) if isinstance(freq, (int, float)) else 1.0
        for i in range(len(w2) - 2):
            tg = w2[i : i + 3]
            counts[tg] = counts.get(tg, 0.0) + wt
            total += wt
    vocab = len(counts) + 1

    def score_text(text):
        s = "^" + re.sub(r"[^a-z]", "", fold_de(text)) + "$"
        ll = 0.0
        n = 0
        for i in range(len(s) - 2):
            c = counts.get(s[i : i + 3], 0.0) + 0.5
            ll += math.log(c / (total + 0.5 * vocab))
            n += 1
        return ll / max(n, 1)

    real_score = score_text("".join(key_map[g] for g in mapped))
    n_trials = 5000
    rng = random.Random(16821004)
    active_keys = sorted(set(mapped))
    active_vals = [key_map[k] for k in active_keys]
    nulls = []
    for _ in range(n_trials):
        shuf = active_vals[:]
        rng.shuffle(shuf)
        smap = dict(zip(active_keys, shuf))
        nulls.append(score_text("".join(smap[g] for g in mapped)))

    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in nulls if x >= real_score)
    res = {
        "target": "dorffler1682oct04",
        "catalogue_id": 1772,
        "lexicon": lex_src,
        "groups_tested": len(mapped),
        "distinct_groups": len(active_keys),
        "n_trials": n_trials,
        "seed": 16821004,
        "real_score": round(real_score, 6),
        "null_mean": round(mean, 6),
        "null_sd": round(sd, 6),
        "null_max": round(max(nulls), 6),
        "z_score": round(z, 3),
        "exceedances": exceed,
        "p_value": round((exceed + 1) / (n_trials + 1), 6),
    }
    OUT_PATH.write_bytes((json.dumps(res, indent=2) + "\n").encode("utf-8"))
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
