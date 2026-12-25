#!/usr/bin/env python3
"""5,000-trial value-permutation test for tellez1913 (outside-sourced Bravo syllabary).

Scores the 99-entry outside-sourced table (unified_bravo_key.tsv; excluding target-only
values 13=d, 20=i, 42=x) and the 98-entry subset without Zacatecas-only 206=noticia
using a Spanish 4-gram log-probability model built from lang/lexicons/es.json.gz,
against 5,000 random shuffles of each table's own syllable values:
  1. Primary corpus: oct14.runs + oct15.runs.
  2. Sibling corpus: sib_1-29-12-30.runs + sib_1-32-3-41_p2.runs.

Note on scope: a shuffled copy of a table whose entries include values originally
hypothesized on oct14/oct15 (even after outside confirmation in Clave #10, sibling
telegrams, or the Zacatecas list) tests whether the specific code-to-syllable mapping
outperforms random permutations of the same value inventory; it is NOT a blind holdout
test on oct14/oct15. For the frozen holdout tests run before seeing oct14/oct15, see
Andrew Beling's rerun_tests.py (candidate.tsv on oct14, candidate15.tsv on oct15).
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


def load_spanish_lexicon(repo_root: Path) -> dict:
    lex_path = repo_root / "lang" / "lexicons" / "es.json.gz"
    if lex_path.exists():
        with gzip.open(lex_path, "rt", encoding="utf-8") as f:
            return json.load(f)
    raw = subprocess.check_output(
        ["git", "-C", str(repo_root), "show", "origin/main:lang/lexicons/es.json.gz"]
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


def parse_runs(path: Path, has_label: bool = False):
    runs = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        if has_label and "\t" in ln:
            ln = ln.split("\t", 1)[1]
        toks = ln.split()
        if toks:
            runs.append(toks)
    return runs


def score_runs(runs, key_map, logp, floor):
    tot = 0.0
    nwin = 0
    for r in runs:
        # Split into contiguous mapped spans (never score across '?' or unmapped codes)
        # Score ONLY 4-grams that straddle at least one token boundary so multi-letter
        # word codes (e.g. 'rebeldes', 'fuerza') never inflate shuffled-table scores.
        span = []
        for t in r:
            if t in key_map:
                span.append(key_map[t])
            else:
                if len(span) >= 2:
                    s = "".join(span)
                    boundaries = set()
                    pos = 0
                    for part in span[:-1]:
                        pos += len(part)
                        boundaries.add(pos)
                    for i in range(len(s) - 3):
                        if any(b in boundaries for b in range(i + 1, i + 4)):
                            tot += logp.get(s[i : i + 4], floor)
                            nwin += 1
                span = []
        if len(span) >= 2:
            s = "".join(span)
            boundaries = set()
            pos = 0
            for part in span[:-1]:
                pos += len(part)
                boundaries.add(pos)
            for i in range(len(s) - 3):
                if any(b in boundaries for b in range(i + 1, i + 4)):
                    tot += logp.get(s[i : i + 4], floor)
                    nwin += 1
    return (tot / nwin) if nwin > 0 else floor, nwin


def run_control(runs, key_map, logp, floor, n_trials=5000, seed=20261225):
    real_sc, nwin = score_runs(runs, key_map, logp, floor)
    keys = sorted(key_map.keys())
    vals = [key_map[k] for k in keys]
    rng = random.Random(seed)
    null_scores = []
    ge = 0
    for _ in range(n_trials):
        rng.shuffle(vals)
        shuf = dict(zip(keys, vals))
        sc, _ = score_runs(runs, shuf, logp, floor)
        null_scores.append(sc)
        if sc >= real_sc:
            ge += 1
    m = statistics.mean(null_scores)
    sd = statistics.stdev(null_scores)
    return {
        "entries": len(key_map),
        "windows": nwin,
        "real_score": round(real_sc, 6),
        "n_trials": n_trials,
        "mean": round(m, 6),
        "sd": round(sd, 6),
        "max": round(max(null_scores), 6),
        "z": round((real_sc - m) / sd, 2),
        "ge": ge,
        "p": round((ge + 1) / (n_trials + 1), 6),
    }


def main():
    repo_root = HERE.parent.parent
    if not (repo_root / "lang").exists() and not (repo_root / ".git").exists():
        repo_root = Path.cwd()
    lex = load_spanish_lexicon(repo_root)
    logp, floor = build_4gram_model(lex)

    tr = str.maketrans("ÁÉÍÓÚÜÑ", "AEIOUUN")
    key_99 = {}
    key_98 = {}
    for ln in (HERE / "unified_bravo_key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 3 and parts[0].isdigit():
            v = re.sub(r"[^A-Z]", "", parts[1].strip().upper().translate(tr))
            key_99[parts[0]] = v
            if parts[2].strip() != "outside_zacatecas":
                key_98[parts[0]] = v

    primary_runs = parse_runs(HERE / "oct14.runs") + parse_runs(HERE / "oct15.runs")
    sibling_runs = parse_runs(HERE / "sib_1-29-12-30.runs", True) + parse_runs(HERE / "sib_1-32-3-41_p2.runs", True)

    out = {
        "outside_99_primary_oct14_oct15": run_control(primary_runs, key_99, logp, floor, 5000, 20261225),
        "outside_98_no_zacatecas_primary_oct14_oct15": run_control(primary_runs, key_98, logp, floor, 5000, 20261225),
        "outside_99_siblings_1_29_12_30_and_1_32_3_41_p2": run_control(sibling_runs, key_99, logp, floor, 5000, 20261226),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
