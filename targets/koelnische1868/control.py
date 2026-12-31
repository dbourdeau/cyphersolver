"""Matched shuffled-key control for koelnische1868 (5,000 random permutations of the 25-letter key,
scored with the repository's de-modern order-4 LM when run inside the repo or generic top-20
German bigrams standalone)."""
import math
import pathlib
import random
import sys

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import derive_key as dk


def main():
    words = dk.load_words()
    scorer_name, score_fn = dk.make_scorer()
    real_key = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
    real_pt = " ".join("".join(real_key[t] for t in w) for w in words)
    real_sc = score_fn(real_pt)
    rng = random.Random(1868)
    keys = list(real_key.keys())
    vals = list(real_key.values())
    nulls = []
    n = 5000
    for _ in range(n):
        perm = vals[:]
        rng.shuffle(perm)
        mp = dict(zip(keys, perm))
        nulls.append(score_fn(" ".join("".join(mp[t] for t in w) for w in words)))
    mean = sum(nulls) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n)
    z = (real_sc - mean) / sd if sd > 0 else float("inf")
    ge = sum(x >= real_sc for x in nulls)
    print(f"koelnische1868 control ({scorer_name}, n={n}):")
    print(f"  real={real_sc:.4f} | null mean={mean:.4f}, sd={sd:.4f}, max={max(nulls):.4f} | z={z:.2f}, ge={ge}/{n}")


if __name__ == "__main__":
    main()
