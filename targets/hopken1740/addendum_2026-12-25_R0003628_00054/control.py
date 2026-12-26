#!/usr/bin/env python3
"""Non-circular 5,000-trial full-key Swedish bigram+trigram control on hopken1740_feb09_p54 (Cat. #2246).

Loads the repository Swedish lexicon (lang/lexicons/sv.json.gz) deterministically from the
repository tree, CYPHERSOLVER_REPO, or `git show origin/main:lang/lexicons/sv.json.gz`.
Raises FileNotFoundError if unavailable (no hand-typed fallback word list).
"""
import gzip
import json
import math
import os
import random
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_PATH = os.path.join(HERE, "key.tsv")
TRANS_PATH = os.path.join(HERE, "transcription.txt")
OUT_PATH = os.path.join(HERE, "control_results.json")


def fold_sv(s):
    s = s.lower()
    for a, b in [("å", "a"), ("ä", "a"), ("ö", "o"), ("é", "e"), ("ü", "u")]:
        s = s.replace(a, b)
    return s


def load_key(path):
    k = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2 and re.fullmatch(r"\d{4}", parts[0].strip()):
                k[parts[0].strip()] = parts[1].strip()
    return k


def load_swedish_lexicon():
    candidates = [
        os.path.join(HERE, "..", "..", "lang", "lexicons", "sv.json.gz"),
        os.path.join(HERE, "..", "..", "..", "lang", "lexicons", "sv.json.gz"),
    ]
    env_repo = os.environ.get("CYPHERSOLVER_REPO")
    if env_repo:
        candidates.insert(0, os.path.join(env_repo, "lang", "lexicons", "sv.json.gz"))
    for rel in candidates:
        p = os.path.normpath(rel)
        if os.path.exists(p):
            with gzip.open(p, "rt", encoding="utf-8") as f:
                data = json.load(f)
            return data, "lang/lexicons/sv.json.gz"
    # Fallback via git show origin/main:lang/lexicons/sv.json.gz (when running in repo or worktree)
    git_roots = [HERE, os.getcwd()]
    if env_repo:
        git_roots.insert(0, env_repo)
    for root in git_roots:
        try:
            raw = subprocess.check_output(
                ["git", "-C", root, "show", "origin/main:lang/lexicons/sv.json.gz"],
                stderr=subprocess.DEVNULL,
            )
            data = json.loads(gzip.decompress(raw).decode("utf-8"))
            return data, "lang/lexicons/sv.json.gz"
        except Exception:
            continue
    raise FileNotFoundError(
        "Could not locate lang/lexicons/sv.json.gz (run inside the cyphersolver repo or set CYPHERSOLVER_REPO)."
    )


def main():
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

    lex_data, lex_src = load_swedish_lexicon()
    bg_counts, tg_counts = {}, {}
    bg_total = tg_total = 0
    items = lex_data.items() if isinstance(lex_data, dict) else ((w, 1) for w in lex_data)
    for w, freq in items:
        if not isinstance(w, str):
            continue
        weight = int(freq) if isinstance(freq, (int, float)) and freq > 0 else 1
        w2 = re.sub(r"[^a-z]", "", fold_sv(w))
        if not w2:
            continue
        for i in range(len(w2) - 1):
            bg = w2[i : i + 2]
            bg_counts[bg] = bg_counts.get(bg, 0) + weight
            bg_total += weight
        w3 = "^" + w2 + "$"
        for i in range(len(w3) - 2):
            tg = w3[i : i + 3]
            tg_counts[tg] = tg_counts.get(tg, 0) + weight
            tg_total += weight
    bg_vocab = len(bg_counts) + 1
    tg_vocab = len(tg_counts) + 1

    def score_text(text):
        s = re.sub(r"[^a-z]", "", fold_sv(text))
        ll = 0.0
        n = 0
        for i in range(len(s) - 1):
            c = bg_counts.get(s[i : i + 2], 0) + 0.5
            ll += math.log(c / (bg_total + 0.5 * bg_vocab))
            n += 1
        for i in range(len(s) - 2):
            c = tg_counts.get(s[i : i + 3], 0) + 0.1
            ll += math.log(c / (tg_total + 0.1 * tg_vocab))
            n += 1
        return ll / max(n, 1)

    real_score = score_text("".join(key_map[g] for g in mapped))
    n_trials = 5000
    rng = random.Random(17400209)
    active_keys = sorted(set(mapped))
    all_keys = sorted(key_map.keys())
    all_vals = [key_map[k] for k in all_keys]
    nulls = []
    for _ in range(n_trials):
        shuf = all_vals[:]
        rng.shuffle(shuf)
        smap = dict(zip(all_keys, shuf))
        nulls.append(score_text("".join(smap[g] for g in mapped)))

    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in nulls if x >= real_score)
    res = {
        "target": "hopken1740_feb09_p54",
        "catalogue_id": 2246,
        "lexicon": lex_src,
        "lexicon_entries": len(lex_data),
        "groups_tested": len(mapped),
        "distinct_groups": len(active_keys),
        "n_trials": n_trials,
        "seed": 17400209,
        "real_score": round(real_score, 6),
        "null_mean": round(mean, 6),
        "null_sd": round(sd, 6),
        "null_max": round(max(nulls), 6),
        "z_score": round(z, 3),
        "exceedances": exceed,
        "p_value": round((exceed + 1) / (n_trials + 1), 6),
    }
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, indent=2, fp=f)
        f.write("\n")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
