"""Non-circular ciphertext-only monoalphabetic key recovery for standard1885darling.
Uses simulated annealing + steepest-ascent swaps scored by the repository's general
en-modern order-4 character language model (lang/lm.py), without reading key.tsv or plaintext.

    python derive_key.py           prints recovered mapping and score
    python derive_key.py --check   verifies that ciphertext-only recovery matches key.tsv on all attested letters"""
import importlib.util
import math
import pathlib
import random
import string
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm

_spec = importlib.util.spec_from_file_location("standard1885darling_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

ALPHA = list(string.ascii_lowercase)
EN_FREQ = "etaoinshrdlcumwfgypbvkjxqz"


def score_mapping(m, scheme, ct_str, mp):
    pt = "".join(mp[c] for c in ct_str)
    s = lm.norm(pt, scheme, spaces=False)
    arr = m.encode(s)
    k = len(arr) - 3
    return float(m.score_idx(arr)) / k if k > 0 else float("-inf")


def solve_ct_only(ct_str, m, scheme, restarts=12, steps=5000, seed=18850130):
    rng = random.Random(seed)
    counts = {c: ct_str.count(c) for c in ALPHA}
    ct_by_freq = sorted(ALPHA, key=lambda c: -counts[c])
    best_mp = None
    best_sc = float("-inf")

    for r in range(restarts):
        if r == 0:
            perm = list(EN_FREQ)
        else:
            perm = list(ALPHA)
            rng.shuffle(perm)
        mp = dict(zip(ct_by_freq, perm))
        sc = score_mapping(m, scheme, ct_str, mp)

        # Simulated annealing
        for step in range(steps):
            t = 0.8 * (0.01 / 0.8) ** (step / steps)
            a, b = rng.sample(ALPHA, 2)
            mp[a], mp[b] = mp[b], mp[a]
            nsc = score_mapping(m, scheme, ct_str, mp)
            if nsc >= sc or rng.random() < math.exp((nsc - sc) / t):
                sc = nsc
            else:
                mp[a], mp[b] = mp[b], mp[a]

        # Deterministic 2-opt steepest ascent polish
        improved = True
        while improved:
            improved = False
            for i in range(26):
                for j in range(i + 1, 26):
                    a, b = ALPHA[i], ALPHA[j]
                    mp[a], mp[b] = mp[b], mp[a]
                    nsc = score_mapping(m, scheme, ct_str, mp)
                    if nsc > sc + 1e-9:
                        sc = nsc
                        improved = True
                    else:
                        mp[a], mp[b] = mp[b], mp[a]

        if sc > best_sc:
            best_sc = sc
            best_mp = dict(mp)

    return best_mp, best_sc


def main():
    spec = lm.registry()[0]["en-modern"]
    scheme = spec["norm"]
    m = lm.load("en-modern", order=4, spaces=False)

    tmap = _d.texts("transcription", "txt")
    ct_chars = []
    for d in _d.DATES:
        for w in _d.words(tmap[d]):
            for ch in w.lower():
                if ch in ALPHA:
                    ct_chars.append(ch)
    ct_str = "".join(ct_chars)
    attested = sorted(set(ct_str))

    rec, sc = solve_ct_only(ct_str, m, scheme)
    print(f"tokens={len(ct_str)} attested_types={len(attested)} score={sc:.5f}")
    print("CT:", "".join(ALPHA))
    print("PT:", "".join(rec[c] for c in ALPHA))

    if "--check" in sys.argv:
        want = dict(l.split("\t")[:2] for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
        diffs = [(c, rec[c], want[c]) for c in attested if rec[c] != want[c]]
        if diffs:
            print("MISMATCH on attested letters:", diffs)
            sys.exit(1)
        print(f"OK: ciphertext-only recovery matches key.tsv on all {len(attested)} attested letters.")


if __name__ == "__main__":
    main()
