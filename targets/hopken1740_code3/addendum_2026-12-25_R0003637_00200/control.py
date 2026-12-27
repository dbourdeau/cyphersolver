#!/usr/bin/env python3
"""Non-circular 5,000-trial full-key cross-boundary Swedish trigram control on hopken1742_apr19_p200 (Cat. #2244)."""
import gzip
import json
import math
import os
import random
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_PATH = os.path.join(HERE, *"../key.tsv".split("/"))
TRANS_PATH = os.path.join(HERE, "transcription.txt")
OUT_PATH = os.path.join(HERE, "control_results.json")


def fold_sv(s):
    s = s.lower()
    for a, b in [("å", "a"), ("ä", "a"), ("ö", "o"), ("é", "e"), ("ü", "u")]:
        s = s.replace(a, b)
    return re.sub(r"[^a-z]", "", s)


def load_key(path):
    k = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2 and re.fullmatch(r"\d{4}", parts[0].strip()):
                k[parts[0].strip()] = fold_sv(parts[1].strip())
    return k


def load_swedish_lexicon(explicit_path=None):
    candidates = []
    if explicit_path:
        candidates.append(explicit_path)
    env_repo = os.environ.get("CYPHERSOLVER_REPO")
    if env_repo:
        candidates.append(os.path.join(env_repo, "lang", "lexicons", "sv.json.gz"))
    candidates.extend([
        os.path.join(HERE, "..", "..", "lang", "lexicons", "sv.json.gz"),
        os.path.join(HERE, "..", "..", "..", "lang", "lexicons", "sv.json.gz"),
    ])
    for rel in candidates:
        p = os.path.normpath(rel)
        if os.path.exists(p):
            with gzip.open(p, "rt", encoding="utf-8") as f:
                data = json.load(f)
            words = data if isinstance(data, list) else data.get("words", list(data.keys()))
            return [w for w in words if isinstance(w, str)], "lang/lexicons/sv.json.gz"
    git_dirs = [env_repo] if env_repo else []
    git_dirs.extend([os.path.normpath(os.path.join(HERE, "..", "..")), HERE])
    for gd in git_dirs:
        if not gd or not os.path.isdir(gd):
            continue
        try:
            raw = subprocess.check_output(
                ["git", "-C", gd, "show", "origin/main:lang/lexicons/sv.json.gz"],
                stderr=subprocess.DEVNULL,
            )
            data = json.loads(gzip.decompress(raw).decode("utf-8"))
            words = data if isinstance(data, list) else data.get("words", list(data.keys()))
            return [w for w in words if isinstance(w, str)], "lang/lexicons/sv.json.gz"
        except Exception:
            continue
    raise FileNotFoundError(
        "Could not locate lang/lexicons/sv.json.gz; run inside targets/<slug>/ or set CYPHERSOLVER_REPO."
    )


def main():
    explicit_lex = sys.argv[1] if len(sys.argv) > 1 else None
    key_map = load_key(KEY_PATH)
    groups = []
    with open(TRANS_PATH, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            body = line.split(":", 1)[1] if ":" in line else line
            body = re.sub(r"\[[^\]]+\]", " ", body)
            groups.extend(re.findall(r"\b\d{4}\b", body))
    mapped = [g for g in groups if g in key_map]

    words, lex_src = load_swedish_lexicon(explicit_lex)
    tg_counts = {}
    tg_total = 0
    for w in words:
        w2 = fold_sv(w)
        for i in range(len(w2) - 2):
            tg = w2[i : i + 3]
            tg_counts[tg] = tg_counts.get(tg, 0) + 1
            tg_total += 1
    tg_vocab = len(tg_counts) + 1

    def score_cross(vals):
        ll = 0.0
        n = 0
        for i in range(len(vals) - 1):
            a, b = vals[i], vals[i + 1]
            if not a or not b:
                continue
            s = a[-2:] + b[:2]
            for j in range(len(s) - 2):
                c = tg_counts.get(s[j : j + 3], 0) + 0.1
                ll += math.log(c / (tg_total + 0.1 * tg_vocab))
                n += 1
        return ll / max(n, 1)

    real_score = score_cross([key_map[g] for g in mapped])
    n_trials = 5000
    rng = random.Random(17420420)
    active_keys = sorted(set(mapped))
    all_keys = sorted(key_map.keys())
    all_vals = [key_map[k] for k in all_keys]
    nulls = []
    for _ in range(n_trials):
        shuf = all_vals[:]
        rng.shuffle(shuf)
        smap = dict(zip(all_keys, shuf))
        nulls.append(score_cross([smap[g] for g in mapped]))

    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in nulls if x >= real_score)
    res = {
        "target": "hopken1742_apr19_p200",
        "catalogue_id": 2244,
        "lexicon": lex_src,
        "lexicon_words": len(words),
        "metric": "cross_group_boundary_trigram_ll",
        "groups_tested": len(mapped),
        "distinct_groups": len(active_keys),
        "n_trials": n_trials,
        "seed": 17420420,
        "real_score": round(real_score, 6),
        "null_mean": round(mean, 6),
        "null_sd": round(sd, 6),
        "null_max": round(max(nulls), 6),
        "z_score": round(z, 3),
        "exceedances": exceed,
        "p_value": round((exceed + 1) / (n_trials + 1), 6),
    }
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=2)
        f.write("\n")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
