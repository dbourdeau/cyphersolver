#!/usr/bin/env python3
"""Ciphertext-only recovery of the reciprocal letter-pair key for beltran1915mar.

Searches the space of fixed-point-free involutions (13 reciprocal pairs on A-Z)
using simulated annealing scored by Spanish 4-gram log-probability built from the
repository's lang/lexicons/es.json.gz, plus a 5,000-trial random-involution null control.
"""
import gzip
import json
import math
import random
import re
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def load_spanish_4gram_model():
    lex_path = HERE.parent.parent / "lang" / "lexicons" / "es.json.gz"
    with gzip.open(lex_path, "rt", encoding="utf-8") as f:
        lex = json.load(f)
    tr = str.maketrans("ÁÉÍÓÚÜÑ", "AEIOUUN")
    counts = {}
    total = 0.0
    for w, freq in lex.items():
        if not isinstance(w, str):
            continue
        s = re.sub(r"[^A-Z]", "", w.upper().translate(tr))
        if len(s) < 4:
            continue
        wt = math.log1p(max(1.0, float(freq) if isinstance(freq, (int, float)) else 1.0))
        for i in range(len(s) - 3):
            g = s[i : i + 4]
            counts[g] = counts.get(g, 0.0) + wt
            total += wt
    floor = math.log(0.01 / max(1.0, total))
    logp = {g: math.log(c / total) for g, c in counts.items()}
    return logp, floor


def load_runs():
    runs = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#") or "\t" not in ln:
            continue
        lbl, body = ln.split("\t", 1)
        if "_R" in lbl:
            runs.append((lbl, re.sub(r"[^A-Z]", "", body.upper())))
    return runs


def score_runs(runs, mp, logp, floor):
    tot = 0.0
    nwin = 0
    for _, r in runs:
        s = "".join(mp[ch] for ch in r)
        for i in range(len(s) - 3):
            tot += logp.get(s[i : i + 4], floor)
            nwin += 1
    return tot / nwin if nwin else floor, nwin


def random_involution(rng):
    letters = list(ALPH)
    rng.shuffle(letters)
    mp = {}
    for i in range(0, 26, 2):
        a, b = letters[i], letters[i + 1]
        mp[a] = b
        mp[b] = a
    return mp


def anneal_involution(runs, logp, floor, restarts=60, steps=4000, seed=20261229):
    rng = random.Random(seed)
    best_mp = None
    best_sc = -1e18
    for _ in range(restarts):
        mp = random_involution(rng)
        sc, _ = score_runs(runs, mp, logp, floor)
        for step in range(steps):
            t = 1.2 * ((0.02 / 1.2) ** (step / steps))
            # Pick two distinct pairs (a,b) and (c,d) and rewire them
            a = ALPH[rng.randrange(26)]
            b = mp[a]
            c = ALPH[rng.randrange(26)]
            while c == a or c == b:
                c = ALPH[rng.randrange(26)]
            d = mp[c]
            cand = dict(mp)
            if rng.random() < 0.5:
                cand[a], cand[c] = c, a
                cand[b], cand[d] = d, b
            else:
                cand[a], cand[d] = d, a
                cand[b], cand[c] = c, b
            csc, _ = score_runs(runs, cand, logp, floor)
            if csc >= sc or rng.random() < math.exp((csc - sc) / t):
                mp, sc = cand, csc
                if sc > best_sc:
                    best_sc = sc
                    best_mp = dict(mp)
    return best_mp, best_sc


def load_published_key():
    mp = {c: c for c in ALPH}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip().upper()] = parts[1].strip().upper()
    return mp


def main():
    logp, floor = load_spanish_4gram_model()
    runs = load_runs()
    pub = load_published_key()
    pub_sc, nwin = score_runs(runs, pub, logp, floor)

    # Free ciphertext-only recovery over all 13-pair involutions
    rec, rec_sc = anneal_involution(runs, logp, floor)
    attested = sorted({ch for _, r in runs for ch in r})
    tok_match = sum(rec[ch] == pub[ch] for _, r in runs for ch in r)
    tok_tot = sum(len(r) for _, r in runs)

    # 5,000-trial random-involution null control
    rng = random.Random(202612291)
    nulls = []
    ge = 0
    for _ in range(5000):
        sc, _ = score_runs(runs, random_involution(rng), logp, floor)
        nulls.append(sc)
        if sc >= pub_sc:
            ge += 1
    mean = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (pub_sc - mean) / sd

    print("=== Ciphertext-only involution recovery (beltran1915mar) ===")
    print(f"Attested cipher letters ({len(attested)}): {''.join(attested)}")
    print(f"Published key score ({nwin} 4-gram windows): {pub_sc:.4f}")
    print(f"Free annealer score: {rec_sc:.4f}")
    print(f"Token agreement (annealer vs key.tsv): {tok_match}/{tok_tot} ({100*tok_match/tok_tot:.1f}%)")
    for lbl, r in runs:
        print(f"  {lbl} annealer : {''.join(rec[ch].lower() for ch in r)}")
        print(f"  {lbl} key.tsv  : {''.join(pub[ch].lower() for ch in r)}")
    print(
        f"5,000-trial random-involution null: mean={mean:.4f}, sd={sd:.4f}, "
        f"max={max(nulls):.4f}, z={z:.2f}, ge={ge}/5000, p={(ge+1)/5001:.6f}"
    )


if __name__ == "__main__":
    main()
