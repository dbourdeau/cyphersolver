#!/usr/bin/env python3
"""5,000-trial random-keyword null control for vilchis1932 (War Ministry 27-letter reversed Beaufort table)."""
import gzip
import json
import math
import random
import re
import statistics
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHA = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
KEYWORD = "SOL"


def load_spanish_lexicon() -> dict:
    candidates = [
        HERE.parent.parent / "lang" / "lexicons" / "es.json.gz",
        Path.cwd() / "lang" / "lexicons" / "es.json.gz",
        Path(r"C:\Users\agp1p\.gemini\antigravity\brain\71da382a-6e97-411a-9c21-a5a36d18b095\scratch\val_mirror\lang\lexicons\es.json.gz"),
    ]
    for p in candidates:
        if p.exists():
            with gzip.open(p, "rt", encoding="utf-8") as f:
                return json.load(f)
    raw = subprocess.check_output(
        ["git", "-C", str(HERE.parent.parent), "show", "origin/main:lang/lexicons/es.json.gz"]
    )
    return json.loads(gzip.decompress(raw).decode("utf-8"))


def build_4gram_model(lex: dict):
    tr = str.maketrans("ÁÉÍÓÚÜÑ", "AEIOUUN")
    counts = {}
    total = 0.0
    for w, freq in lex.items():
        if not isinstance(w, str):
            continue
        wt = float(freq) if isinstance(freq, (int, float)) else 1.0
        s = re.sub(r"[^A-Z]", "", w.upper().translate(tr))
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


def load_runs():
    runs = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        if "\t" in ln:
            lbl, body = ln.split("\t", 1)
            if lbl.startswith("R"):
                nums = [int(x) for x in re.findall(r"\d+", body)]
                if nums:
                    runs.append(nums)
    return runs


def score_runs(runs, shifts, logp, floor):
    tot = 0.0
    nwin = 0
    per = len(shifts)
    for r in runs:
        s = "".join(ALPHA[(shifts[i % per] - (c - 1)) % 27] for i, c in enumerate(r) if 1 <= c <= 27)
        s = s.replace("Ñ", "N")
        for i in range(len(s) - 3):
            tot += logp.get(s[i : i + 4], floor)
            nwin += 1
    return (tot / nwin) if nwin else floor, nwin


def main():
    lex = load_spanish_lexicon()
    logp, floor = build_4gram_model(lex)
    runs = load_runs()
    real_shifts = [ALPHA.index(ch) for ch in KEYWORD]
    real_sc, nwin = score_runs(runs, real_shifts, logp, floor)
    rng = random.Random(202612290)
    nulls = []
    ge = 0
    n_trials = 5000
    per = len(real_shifts)
    for _ in range(n_trials):
        sh = [rng.randrange(27) for _ in range(per)]
        if sh == real_shifts:
            sh[0] = (sh[0] + 1) % 27
        sc, _ = score_runs(runs, sh, logp, floor)
        nulls.append(sc)
        if sc >= real_sc:
            ge += 1
    m = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    res = {
        "target": "vilchis1932",
        "keyword": KEYWORD,
        "period": per,
        "windows": nwin,
        "real_score": round(real_sc, 6),
        "n_trials": n_trials,
        "mean": round(m, 6),
        "sd": round(sd, 6),
        "max": round(max(nulls), 6),
        "z": round((real_sc - m) / sd, 2),
        "ge": ge,
        "p": round((ge + 1) / (n_trials + 1), 6),
    }
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
