#!/usr/bin/env python3
"""Non-circular 5,000-trial Swedish character-ngram control for hopken1740_code3/addendum_2026-12-25_R0003637_00231-00244.

Loads the repository Swedish lexicon (lang/lexicons/sv.json.gz) deterministically
via CYPHERSOLVER_REPO, relative repo root, or `git show origin/main:lang/lexicons/sv.json.gz`.
No hand-typed fallback word list and no local machine paths.
"""
from collections import Counter
import gzip
import json
import math
import os
from pathlib import Path
import random
import re
import subprocess

HERE = Path(__file__).resolve().parent
SPREADS = ["00231", "00236", "00240", "00244"]
TRIALS = 5000
SEED = 17420521


def _load_sv_lexicon() -> dict[str, int]:
    candidates = []
    env_repo = os.environ.get("CYPHERSOLVER_REPO")
    if env_repo:
        candidates.append(Path(env_repo) / "lang" / "lexicons" / "sv.json.gz")
    for parent in HERE.parents:
        candidates.append(parent / "lang" / "lexicons" / "sv.json.gz")
    for p in candidates:
        if p.is_file():
            with gzip.open(p, "rt", encoding="utf-8") as f:
                return json.load(f)
    # Fallback: git show from repository containing CYPHERSOLVER_REPO or cwd
    for root in ([Path(env_repo)] if env_repo else []) + [HERE, Path.cwd()]:
        try:
            raw = subprocess.check_output(
                ["git", "-C", str(root), "show", "origin/main:lang/lexicons/sv.json.gz"],
                stderr=subprocess.DEVNULL,
            )
            return json.loads(gzip.decompress(raw).decode("utf-8"))
        except Exception:
            continue
    raise FileNotFoundError(
        "Could not locate lang/lexicons/sv.json.gz. Set CYPHERSOLVER_REPO to the cyphersolver repo root."
    )


def _norm_sv(s: str) -> str:
    s = s.lower()
    s = s.replace("å", "a").replace("ä", "a").replace("ö", "o").replace("w", "v")
    return re.sub(r"[^a-z]", "", s)


def _build_ngram_model(lex: dict[str, int]):
    bi = Counter()
    tri = Counter()
    for word, cnt in lex.items():
        nw = _norm_sv(word)
        if len(nw) < 2:
            continue
        w = max(1, int(cnt))
        for i in range(len(nw) - 1):
            bi[nw[i:i + 2]] += w
        for i in range(len(nw) - 2):
            tri[nw[i:i + 3]] += w
    bi_tot = sum(bi.values()) + 26 * 26
    tri_tot = sum(tri.values()) + 26 * 26 * 26
    bi_log = {k: math.log((v + 1) / bi_tot) for k, v in bi.items()}
    tri_log = {k: math.log((v + 1) / tri_tot) for k, v in tri.items()}
    bi_def = math.log(1 / bi_tot)
    tri_def = math.log(1 / tri_tot)
    return bi_log, tri_log, bi_def, tri_def


def _score_text(text: str, bi_log, tri_log, bi_def, tri_def) -> float:
    n = len(text)
    if n < 3:
        return -20.0
    s_bi = sum(bi_log.get(text[i:i + 2], bi_def) for i in range(n - 1)) / (n - 1)
    s_tri = sum(tri_log.get(text[i:i + 3], tri_def) for i in range(n - 2)) / (n - 2)
    return 0.4 * s_bi + 0.6 * s_tri


def main():
    lex = _load_sv_lexicon()
    bi_log, tri_log, bi_def, tri_def = _build_ngram_model(lex)

    key = {}
    for line in (HERE.parent / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = line.split("\t")
        if len(parts) >= 2 and parts[0].strip().isdigit():
            key[parts[0].strip()] = _norm_sv(parts[1].strip())

    mapped_stream = []
    for sp in SPREADS:
        for line in (HERE / f"transcription_{sp}.txt").read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or ":" not in line:
                continue
            _, rest = line.split(":", 1)
            for tok in re.findall(r"\b\d{4}\b", rest):
                if tok in key and key[tok]:
                    mapped_stream.append(tok)

    distinct_codes = sorted(set(mapped_stream))
    real_vals = [key[c] for c in distinct_codes]
    real_text = "".join(key[c] for c in mapped_stream)
    real_score = _score_text(real_text, bi_log, tri_log, bi_def, tri_def)

    rng = random.Random(SEED)
    null_scores = []
    for _ in range(TRIALS):
        perm = real_vals[:]
        rng.shuffle(perm)
        pmap = dict(zip(distinct_codes, perm))
        txt = "".join(pmap[c] for c in mapped_stream)
        null_scores.append(_score_text(txt, bi_log, tri_log, bi_def, tri_def))

    mean = sum(null_scores) / len(null_scores)
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / len(null_scores))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= real_score)
    p_val = (exceed + 1) / (TRIALS + 1)

    res = {
        "lexicon_entries": len(lex),
        "mapped_groups": len(mapped_stream),
        "distinct_mapped_groups": len(distinct_codes),
        "trials": TRIALS,
        "seed": SEED,
        "real_score": round(real_score, 6),
        "null_mean": round(mean, 6),
        "null_sd": round(sd, 6),
        "null_max": round(max(null_scores), 6),
        "z_score": round(z, 3),
        "exceedances": exceed,
        "p_value": round(p_val, 6),
    }
    (HERE / "control_results.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
