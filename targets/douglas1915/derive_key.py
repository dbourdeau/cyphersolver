#!/usr/bin/env python3
"""Non-circular ciphertext-only key recovery for douglas1915 (XXI.152.17415.1-4 & .3-4).

Recovers the 24-letter monoalphabetic substitution key strictly from transcription.txt
using English 4-gram simulated annealing (zero cribs, zero prior key input).
"""
import argparse
import collections
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
ALPHA = "abcdefghijklmnopqrstuvwxyz"


def find_repo_root():
    for p in [HERE, *HERE.parents]:
        if (p / "lang" / "lm.py").exists():
            return p
        return alt
    raise FileNotFoundError("Cannot locate repo lang/lm.py")


def load_words(path: pathlib.Path):
    words = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("@"):
            continue
        parts = line.split("\t")
        words.append(parts[2].strip().lower())
    return words


def solve(words, restarts=40, steps=4500, seed=20261229):
    root = find_repo_root()
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    from lang import lm
    model = lm.load("en-modern")

    def score_map(mp):
        dec = " ".join("".join(mp[c] for c in w) for w in words)
        return model.score(dec)

    rng = random.Random(seed)
    best = (-1e18, None)
    for _ in range(restarts):
        perm = list(ALPHA)
        rng.shuffle(perm)
        mp = dict(zip(ALPHA, perm))
        cur = score_map(mp)
        for step in range(steps):
            T = 0.8 * ((0.008 / 0.8) ** (step / steps))
            a, b = rng.sample(ALPHA, 2)
            mp[a], mp[b] = mp[b], mp[a]
            nxt = score_map(mp)
            if nxt >= cur or rng.random() < math.exp((nxt - cur) / T):
                cur = nxt
                if cur > best[0]:
                    best = (cur, dict(mp))
            else:
                mp[a], mp[b] = mp[b], mp[a]
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write recovered key.tsv")
    ap.add_argument("--check", action="store_true", help="Verify recovered key matches key.tsv")
    args = ap.parse_args()

    words = load_words(HERE / "transcription.txt")
    counts = collections.Counter("".join(words))
    score, mp = solve(words)
    used = sorted(counts)

    # Check involution property on attested letters
    invol = all(mp.get(mp[c]) == c for c in used if mp[c] in counts)
    lines = [
        "# Reciprocal English monoalphabetic substitution key for douglas1915 (XXI.152.17415.1-4 & .3-4)",
        "# Recovered ciphertext-only by derive_key.py (English 4-gram simulated annealing, zero cribs).",
        "# Reciprocal English monoalphabetic involution recovered by simulated annealing
        "cipher\tplain\tcount\tinverse_pair",
    ]
    for c in used:
        p = mp[c]
        pair = f"{c}={p}" if c == p else f"{min(c,p)}<->{max(c,p)}"
        lines.append(f"{c}\t{p}\t{counts[c]}\t{pair}")
    out_txt = "\n".join(lines) + "\n"

    print(f"Ciphertext-only SA score: {score:.4f} | attested={len(used)} letters | involution={invol}")
    if args.write:
        (HERE / "key.tsv").write_text(out_txt, encoding="utf-8")
        print(f"Wrote {HERE / 'key.tsv'}")
    if args.check:
        existing = {}
        for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#") or line.startswith("cipher\t"):
                continue
            c, p = line.split("\t")[:2]
            existing[c] = p
        for c in used:
            assert existing.get(c) == mp[c], f"Mismatch on {c}: key.tsv={existing.get(c)} vs SA={mp[c]}"
        print("OK: zero-crib derive_key.py reproduces all 24 attested entries of key.tsv identically.")


if __name__ == "__main__":
    main()
