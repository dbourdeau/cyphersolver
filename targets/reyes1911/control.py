#!/usr/bin/env python3
"""Statistical null control for reyes1911 (cat. #13098).
Measures the fraction of ciphertext digits compatible with the published Spanish
reading under the recovered 10-digit polyphonic table vs. 2,000 random permutations
of the 10 digit labels.
"""
from __future__ import annotations
import math, random, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent

POLY = {
    "0": set("j"),
    "1": set("akls"),
    "2": set("btu"),
    "3": set("cm"),
    "4": set("dnv"),
    "5": set("enwx"),
    "6": set("foy"),
    "7": set("gpz"),
    "8": set("hq"),
    "9": set("ir"),
}

def fold(s: str) -> str:
    s = re.sub(r"\[[^\]]*\]", "", s)
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if "a" <= c <= "z")

def load_pairs() -> list[tuple[list[str], str]]:
    runs = []
    cur = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"): continue
        for part in re.split(r"(\{[^}]*\})", s):
            part = part.strip()
            if not part: continue
            if part.startswith("{") and part.endswith("}"):
                if cur:
                    runs.append(cur)
                    cur = []
            else:
                digs = re.findall(r"\d", part)
                if digs:
                    cur.extend(digs)
    if cur:
        runs.append(cur)
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    body = txt[txt.index("## Reading"):]
    spans = re.findall(r"⟦([^⟧]+)⟧", body)
    pairs = []
    for digs, sp in zip(runs, spans):
        # keep only exact-length spans (unmarked)
        if "[" not in sp and len(digs) == len(fold(sp)):
            pairs.append((digs, fold(sp)))
    return pairs

def main() -> int:
    pairs = load_pairs()
    tot = sum(len(d) for d, _ in pairs)
    def score(pmap: dict[str, set[str]]) -> float:
        hits = sum(1 for digs, txt in pairs for d, ch in zip(digs, txt) if ch in pmap[d])
        return hits / tot

    real_score = score(POLY)
    rng = random.Random(13098)
    ds = list(POLY.keys())
    vs = [POLY[d] for d in ds]
    n_trials = 2000
    null_scores = []
    for _ in range(n_trials):
        shuf = vs[:]
        rng.shuffle(shuf)
        null_scores.append(score(dict(zip(ds, shuf))))

    mean = sum(null_scores) / n_trials
    std = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / n_trials)
    z = (real_score - mean) / std if std > 0 else 0.0
    ge = sum(1 for x in null_scores if x >= real_score)
    print(f"Control for reyes1911 (cat. #13098):")
    print(f"  Aligned exact-length digits: {tot} across {len(pairs)} run(s)")
    print(f"  Real key match rate: {real_score:.4f}")
    print(f"  Null mean +/- std (n={n_trials}): {mean:.4f} +/- {std:.4f} (best={max(null_scores):.4f})")
    print(f"  Z-score: {z:.2f}, p <= {(ge + 1) / (n_trials + 1):.6f} ({ge}/{n_trials} >= real)")
    if z < 3.0 or ge > 0:
        print("FAIL", file=sys.stderr)
        return 1
    print("PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
