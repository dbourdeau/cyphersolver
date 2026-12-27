"""Non-circular 5,000-trial statistical control for Höpken & Carlson R0003635_00158 (Cat. #2247).

Permutes the mapping between the distinct cipher code groups occurring on R0003635_00158
and their values in key_1742.tsv across 5,000 random bijections, scoring cross-group
Swedish 4-grams strictly from the repository's shared lexicon (lang/lexicons/sv.json.gz).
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


def load_sv_lexicon(repo_root: Path) -> dict:
    lex_path = repo_root / "lang" / "lexicons" / "sv.json.gz"
    if lex_path.exists():
        with gzip.open(lex_path, "rt", encoding="utf-8") as f:
            return json.load(f)
    raw = subprocess.check_output(
        ["git", "-C", str(repo_root), "show", "origin/main:lang/lexicons/sv.json.gz"]
    )
    return json.loads(gzip.decompress(raw).decode("utf-8"))


def fold_sv(s: str) -> str:
    return re.sub(r"[^a-zåäö]", "", s.lower().replace("w", "v").replace("é", "e"))


def build_4gram_model(lex: dict):
    counts = {}
    total = 0.0
    for w, freq in lex.items():
        if not isinstance(w, str):
            continue
        wt = float(freq) if isinstance(freq, (int, float)) else 1.0
        s = fold_sv(w)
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


def load_data():
    mp = {}
    for line in (HERE / "../key_1742.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        if len(p) >= 2 and p[0].strip().isdigit():
            mp[p[0].strip()] = fold_sv(p[1].strip())
    seqs = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        _, body = line.split("|", 1)
        # Split on clear words (<...>) or unmapped groups so we only score contiguous cipher runs
        cur = []
        for tok in body.split():
            if tok.startswith("<") or tok not in mp:
                if len(cur) >= 2:
                    seqs.append(cur)
                cur = []
            else:
                cur.append(tok)
        if len(cur) >= 2:
            seqs.append(cur)
    return mp, seqs


def score_cross_boundary(seqs, mp, logp, floor):
    tot = 0.0
    nwin = 0
    for toks in seqs:
        parts = [mp[t] for t in toks]
        s = "".join(parts)
        if len(s) < 4:
            continue
        bounds = set()
        pos = 0
        for p in parts[:-1]:
            pos += len(p)
            bounds.add(pos)
        for i in range(len(s) - 3):
            if any(b in bounds for b in range(i + 1, i + 4)):
                tot += logp.get(s[i : i + 4], floor)
                nwin += 1
    return (tot / nwin) if nwin > 0 else floor, nwin


def main():
    repo_root = HERE.parent.parent.parent
    if not (repo_root / "lang").exists() and not (repo_root / ".git").exists():
        repo_root = Path.cwd()
    lex = load_sv_lexicon(repo_root)
    logp, floor = build_4gram_model(lex)
    mp, seqs = load_data()

    used_codes = sorted({t for s in seqs for t in s})
    vals = [mp[c] for c in used_codes]
    real_sc, nwin = score_cross_boundary(seqs, mp, logp, floor)

    rng = random.Random(SEED)
    null_scores = []
    for _ in range(N_TRIALS):
        shuf = vals[:]
        rng.shuffle(shuf)
        rmp = dict(zip(used_codes, shuf))
        sc, _ = score_cross_boundary(seqs, rmp, logp, floor)
        null_scores.append(sc)

    mu = statistics.mean(null_scores)
    sd = statistics.stdev(null_scores)
    z = (real_sc - mu) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= real_sc)
    p_emp = (exceed + 1) / (N_TRIALS + 1)
    out = {
        "lexicon": "lang/lexicons/sv.json.gz",
        "windows": nwin,
        "distinct_codes": len(used_codes),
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
