"""Non-circular 5,000-trial statistical control for Wolfenbüttel 80.4 Aug. 8° f. 105r (Cat. #3897).

Tests the unchanged 13-sign subset of targets/wolfenbuettel80/key.tsv on the 48 cipher signs
of f. 105r against 5,000 uniformly random 1-to-1 assignments into the 23-letter Latin alphabet,
scoring Latin 3-grams strictly from the repository's shared Latin lexicon (lang/lexicons/la.json.gz)
with zero hand-picked bigrams or target-specific weights.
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
N_TRIALS = 5000
SEED = 20261225
ALPHA23 = list("abcdefghiklmnopqrstuxyz")


def load_la_lexicon(repo_root: Path) -> dict:
    lex_path = repo_root / "lang" / "lexicons" / "la.json.gz"
    if lex_path.exists():
        with gzip.open(lex_path, "rt", encoding="utf-8") as f:
            return json.load(f)
    raw = subprocess.check_output(
        ["git", "-C", str(repo_root), "show", "origin/main:lang/lexicons/la.json.gz"]
    )
    return json.loads(gzip.decompress(raw).decode("utf-8"))


def fold_la(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower().replace("v", "u").replace("j", "i"))


def build_trigram_model(lex: dict):
    counts = {}
    total = 0.0
    for w, freq in lex.items():
        if not isinstance(w, str):
            continue
        wt = float(freq) if isinstance(freq, (int, float)) else 1.0
        s = fold_la(w)
        if len(s) < 3:
            continue
        w_eff = math.log1p(max(1.0, wt))
        for i in range(len(s) - 2):
            g = s[i : i + 3]
            counts[g] = counts.get(g, 0.0) + w_eff
            total += w_eff
    floor = math.log(0.01 / max(1.0, total))
    logp = {g: math.log(c / total) for g, c in counts.items()}
    return logp, floor


def load_data():
    mp = {}
    for line in (HERE / "../key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if line.strip():
            parts = line.split("\t")
            mp[parts[0]] = fold_la(parts[1])
    words = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        _, body = line.split("|", 1)
        words.append(body.strip().split())
    return mp, words


def score(words, mp, logp, floor):
    tot = 0.0
    nwin = 0
    for w in words:
        s = "".join(mp[u] for u in w)
        for i in range(len(s) - 2):
            tot += logp.get(s[i : i + 3], floor)
            nwin += 1
    return (tot / nwin) if nwin > 0 else floor, nwin


def main():
    repo_root = HERE.parent.parent.parent
    if not (repo_root / "lang").exists() and not (repo_root / ".git").exists():
        repo_root = Path.cwd()
    lex = load_la_lexicon(repo_root)
    logp, floor = build_trigram_model(lex)
    key, words = load_data()

    syms = sorted({u for w in words for u in w})
    real_sc, nwin = score(words, key, logp, floor)
    rng = random.Random(SEED)
    null_scores = []
    for _ in range(N_TRIALS):
        perm = rng.sample(ALPHA23, len(syms))
        rmp = dict(zip(syms, perm))
        sc, _ = score(words, rmp, logp, floor)
        null_scores.append(sc)
    mu = statistics.mean(null_scores)
    sd = statistics.stdev(null_scores)
    z = (real_sc - mu) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= real_sc)
    p_emp = (exceed + 1) / (N_TRIALS + 1)
    out = {
        "lexicon": "lang/lexicons/la.json.gz",
        "windows": nwin,
        "signs": sum(len(w) for w in words),
        "distinct_signs": len(syms),
        "n_trials": N_TRIALS,
        "real_score": round(real_sc, 6),
        "mean": round(mu, 6),
        "sd": round(sd, 6),
        "max": round(max(null_scores), 6),
        "z": round(z, 2),
        "ge": exceed,
        "p": round(p_emp, 6),
    }
    print(json.dumps(out, indent=2))
    assert z >= 4.0 and p_emp <= 0.001, "Control Z-score/p-value below threshold!"


if __name__ == "__main__":
    main()
