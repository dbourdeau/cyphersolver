"""Non-circular 5,000-trial statistical control for Kircher's 12x12 syllable transposition (Cat. #478).

Compares the cross-cell Latin 4-gram log-likelihood of Kircher's 1..144 reading order
against 5,000 uniformly random permutations of the 144 syllable cells, using strictly
the repository's shared Latin lexicon (lang/lexicons/la.json.gz) — zero hand-picked
or target-specific syllables.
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


def build_4gram_model(lex: dict):
    counts = {}
    total = 0.0
    for w, freq in lex.items():
        if not isinstance(w, str):
            continue
        wt = float(freq) if isinstance(freq, (int, float)) else 1.0
        s = fold_la(w)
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


def load_cells():
    nums = json.loads((HERE / "key.json").read_text(encoding="utf-8"))["key_grid_f179v"]
    syls = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        _, body = line.split("|", 1)
        syls.append(body.strip().split())
    pos = {}
    for r in range(12):
        for c in range(12):
            pos[nums[r][c]] = fold_la(syls[r][c])
    return [pos[i] for i in range(1, 145)]


def score_cross_cell(seq, logp, floor):
    s = "".join(seq)
    bounds = set()
    pos = 0
    for part in seq[:-1]:
        pos += len(part)
        bounds.add(pos)
    tot = 0.0
    nwin = 0
    for i in range(len(s) - 3):
        if any(b in bounds for b in range(i + 1, i + 4)):
            tot += logp.get(s[i : i + 4], floor)
            nwin += 1
    return (tot / nwin) if nwin > 0 else floor, nwin


def main():
    repo_root = HERE.parent.parent
    if not (repo_root / "lang").exists() and not (repo_root / ".git").exists():
        repo_root = Path.cwd()
    lex = load_la_lexicon(repo_root)
    logp, floor = build_4gram_model(lex)

    ordered = load_cells()
    real_sc, nwin = score_cross_cell(ordered, logp, floor)
    rng = random.Random(SEED)
    null_scores = []
    buf = ordered[:]
    for _ in range(N_TRIALS):
        rng.shuffle(buf)
        sc, _ = score_cross_cell(buf, logp, floor)
        null_scores.append(sc)
    mu = statistics.mean(null_scores)
    sd = statistics.stdev(null_scores)
    z = (real_sc - mu) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= real_sc)
    p_emp = (exceed + 1) / (N_TRIALS + 1)
    out = {
        "lexicon": "lang/lexicons/la.json.gz",
        "windows": nwin,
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
    assert z >= 3.0 and p_emp <= 0.001, "Control Z-score/p-value below threshold!"


if __name__ == "__main__":
    main()
