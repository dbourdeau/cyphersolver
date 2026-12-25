#!/usr/bin/env python3
"""Deterministic 5,000-trial cross-group-boundary Swedish trigram control for hopken1741_code2_bundle (Cat. #2247)."""
import gzip, json, math, os, pathlib, random, re, subprocess

HERE = pathlib.Path(__file__).resolve().parent


def load_swedish_lexicon():
    candidates = [
        HERE.parents[1] / "lang" / "lexicons" / "sv.json.gz",
        HERE.parents[2] / "lang" / "lexicons" / "sv.json.gz",
    ]
    env_repo = os.environ.get("CYPHERSOLVER_REPO", "").strip()
    if env_repo:
        candidates.insert(0, pathlib.Path(env_repo) / "lang" / "lexicons" / "sv.json.gz")
    for p in candidates:
        if p.exists():
            with gzip.open(p, "rt", encoding="utf-8") as fh:
                data = json.load(fh)
            words = data if isinstance(data, list) else data.get("words", list(data.keys()))
            return [w.lower() for w in words if isinstance(w, str)], "lang/lexicons/sv.json.gz"
    git_dirs = [env_repo] if env_repo and os.path.isdir(env_repo) else []
    git_dirs.extend([str(HERE.parents[1]), os.getcwd()])
    for gd in git_dirs:
        try:
            raw = subprocess.check_output(
                ["git", "-C", gd, "show", "origin/main:lang/lexicons/sv.json.gz"],
                stderr=subprocess.DEVNULL,
            )
            data = json.loads(gzip.decompress(raw).decode("utf-8"))
            words = data if isinstance(data, list) else data.get("words", list(data.keys()))
            return [w.lower() for w in words if isinstance(w, str)], "origin/main:lang/lexicons/sv.json.gz"
        except Exception:
            pass
    raise FileNotFoundError("Could not locate lang/lexicons/sv.json.gz (run inside cyphersolver repo or set CYPHERSOLVER_REPO)")


def load_key():
    k = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip().isdigit():
            k[parts[0].strip()] = parts[1].strip().lower()
    return k


def load_cipher_lines():
    lines = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or ":" not in s:
            continue
        body = re.sub(r"\[[^\]]+\]", " ", s.split(":", 1)[1])
        groups = re.findall(r"\b\d{4}\b", body)
        if groups:
            lines.append(groups)
    return lines


def build_trigram_lm(words):
    counts = {}
    total = 0
    for w in words:
        s = f"^{w}$"
        for i in range(len(s) - 2):
            tg = s[i : i + 3]
            counts[tg] = counts.get(tg, 0) + 1
            total += 1
    alpha = 0.5
    vocab = len(counts) + 1
    denom = total + alpha * vocab
    log_def = math.log(alpha / denom)
    lm = {tg: math.log((c + alpha) / denom) for tg, c in counts.items()}
    return lm, log_def


def score_cross_boundary(lines, mapping, lm, log_def):
    tot = 0.0
    n = 0
    for groups in lines:
        for i in range(len(groups) - 1):
            a = mapping.get(groups[i])
            b = mapping.get(groups[i + 1])
            if not a or not b:
                continue
            la, lb = len(a), len(b)
            ab = a + b
            # Score trigrams straddling the group boundary
            for start in range(max(0, la - 2), min(la, len(ab) - 2)):
                tot += lm.get(ab[start : start + 3], log_def)
                n += 1
    return tot / n if n else log_def


def main():
    key = load_key()
    lines = load_cipher_lines()
    words, lex_src = load_swedish_lexicon()
    lm, log_def = build_trigram_lm(words)

    used_codes = sorted({g for groups in lines for g in groups if g in key})
    used_vals = [key[c] for c in used_codes]
    real_ll = score_cross_boundary(lines, key, lm, log_def)

    rng = random.Random(22471741)
    trials = 5000
    nulls = []
    exceed = 0
    for _ in range(trials):
        perm = used_vals[:]
        rng.shuffle(perm)
        pmap = dict(zip(used_codes, perm))
        sc = score_cross_boundary(lines, pmap, lm, log_def)
        nulls.append(sc)
        if sc >= real_ll:
            exceed += 1
    mu = sum(nulls) / trials
    sd = math.sqrt(sum((x - mu) ** 2 for x in nulls) / trials)
    z = (real_ll - mu) / sd if sd > 0 else 0.0
    res = {
        "trials": trials,
        "seed": 22471741,
        "lexicon": lex_src,
        "lexicon_words": len(words),
        "total_groups": sum(len(g) for g in lines),
        "mapped_groups": sum(1 for g in lines for x in g if x in key),
        "distinct_mapped_codes": len(used_codes),
        "real_ll": round(real_ll, 6),
        "null_mean": round(mu, 6),
        "null_sd": round(sd, 6),
        "z_score": round(z, 3),
        "null_ge_real": exceed,
        "p_empirical": round((exceed + 1) / (trials + 1), 6),
    }
    (HERE / "control_results.json").write_bytes((json.dumps(res, indent=2) + "\n").encode("utf-8"))
    print(json.dumps(res, indent=2))
    assert exceed == 0 and z > 4.0


if __name__ == "__main__":
    main()
