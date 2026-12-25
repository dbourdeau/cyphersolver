#!/usr/bin/env python3
"""Non-circular 5,000-trial shuffled-key Swedish trigram control on frozen transcription."""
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

# Fallback Swedish vocabulary if repo lexicon is unavailable
FALLBACK_SV = (
    "och att det som en ett med for til till af av pa paa wid vid man han hon wij vi de den "
    "dem sig sin sitt sina har hade hafwa hafwer skal skulle kan kunde wille willa war wara "
    "blifwit blifwa blef ar aer ej icke uti utan men dock likwal eller samt om nar hwar "
    "hwad hwilken hwilket hwilka hwarpa hwarest porten ottomanska ryska franska swerige "
    "ambassadeur minister sultan konung kriget freden courier petersburg constantinopel "
    "efter under ofwer emot fran ifran igenom genom allenast emedlertid dageligen snart "
    "narmare kunna forsakrade beratta communicerat proponera marchera ordres affairerne "
    "instructioner gräntzecommissarierne tidningen affectation ombrage allarmera"
).split()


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
    # Try standard cyphersolver repo path relative to targets/<target>/
    for rel in [
        os.path.join(HERE, "..", "..", "lang", "lexicons", "sv.json.gz"),
        os.path.join(HERE, "..", "..", "..", "lang", "lexicons", "sv.json.gz"),
    ]:
        p = os.path.normpath(rel)
        if os.path.exists(p):
            with gzip.open(p, "rt", encoding="utf-8") as f:
                data = json.load(f)
            words = data if isinstance(data, list) else data.get("words", list(data.keys()))
            return [w for w in words if isinstance(w, str)], p

    # Try CYPHERSOLVER_REPO env var or git show from repo/cwd (no hardcoded local paths)
    env_repo = os.environ.get("CYPHERSOLVER_REPO", "").strip()
    git_dirs = [env_repo] if env_repo and os.path.isdir(env_repo) else []
    git_dirs.extend([os.path.normpath(os.path.join(HERE, "..", "..")), os.getcwd()])
    for repo_dir in git_dirs:
        p = os.path.join(repo_dir, "lang", "lexicons", "sv.json.gz")
        if os.path.exists(p):
            with gzip.open(p, "rt", encoding="utf-8") as f:
                data = json.load(f)
            words = data if isinstance(data, list) else data.get("words", list(data.keys()))
            return [w for w in words if isinstance(w, str)], "lang/lexicons/sv.json.gz"
        try:
            raw = subprocess.check_output(
                ["git", "-C", repo_dir, "show", "origin/main:lang/lexicons/sv.json.gz"],
                stderr=subprocess.DEVNULL,
            )
            data = json.loads(gzip.decompress(raw).decode("utf-8"))
            words = data if isinstance(data, list) else data.get("words", list(data.keys()))
            return [w for w in words if isinstance(w, str)], "origin/main:lang/lexicons/sv.json.gz"
        except Exception:
            pass
    return FALLBACK_SV, "embedded_fallback"


def main():
    key_map = load_key(KEY_PATH)
    with open(TRANS_PATH, encoding="utf-8") as f:
        lines = [l for l in f.read().splitlines() if l.strip() and not l.startswith("#")]
    cipher_only = "\n".join(re.sub(r"\[[^\]]+\]", " ", l.split(":", 1)[1] if ":" in l else l) for l in lines)
    groups = re.findall(r"\b\d{4}\b", cipher_only)
    mapped = [g for g in groups if g in key_map]

    words, lex_src = load_swedish_lexicon()
    counts = {}
    total = 0
    for w in words:
        w2 = "^" + re.sub(r"[^a-z]", "", fold_sv(w)) + "$"
        for i in range(len(w2) - 2):
            tg = w2[i : i + 3]
            counts[tg] = counts.get(tg, 0) + 1
            total += 1
    vocab = len(counts) + 1

    def score(text):
        clean = re.sub(r"[^a-z]+", " ", fold_sv(text)).strip()
        s = "^" + clean.replace(" ", "$^") + "$"
        ll = 0.0
        n = 0
        for i in range(len(s) - 2):
            c = counts.get(s[i : i + 3], 0) + 0.1
            ll += math.log(c / (total + 0.1 * vocab))
            n += 1
        return ll / max(n, 1)

    real_score = score("".join(key_map[g] for g in mapped))
    n_trials = 5000
    rng = random.Random(17410731)
    klist = sorted(key_map.keys())
    vlist = [key_map[k] for k in klist]
    nulls = []
    for _ in range(n_trials):
        shuf = vlist[:]
        rng.shuffle(shuf)
        smap = dict(zip(klist, shuf))
        nulls.append(score("".join(smap[g] for g in mapped)))

    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in nulls if x >= real_score)
    p_emp = (exceed + 1) / (n_trials + 1)

    res = {
        "trials": n_trials,
        "seed": 17410731,
        "lexicon": lex_src,
        "total_groups": len(groups),
        "mapped_groups": len(mapped),
        "coverage": round(len(mapped) / len(groups), 4),
        "real_ll": round(real_score, 6),
        "null_mean": round(mean, 6),
        "null_sd": round(sd, 6),
        "z_score": round(z, 3),
        "null_ge_real": exceed,
        "p_empirical": round(p_emp, 6),
    }
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=2)
        f.write("\n")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
