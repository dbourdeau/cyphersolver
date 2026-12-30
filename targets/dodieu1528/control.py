"""Random-key permutation control for Dodieu's Cipher 1 (dodieu1528).

Scores the published key.tsv against N=2000 random keys with identical length-class structure
(values permuted within each plaintext length class; nulls kept as nulls) using the repo's
period French character language model (fr-1530-despatches, order 4, no spaces).

  python targets/dodieu1528/control.py [n_trials]
"""
import csv
import math
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402


def load_key():
    key = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            val = row["value"].strip()
            key[sign] = "" if val == "-" else val
    return key


def load_tokens():
    toks = []
    for name in ("transcription_1528jul26.txt", "transcription_1529jun15.txt"):
        for raw in (HERE / name).read_text(encoding="utf-8").splitlines():
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            _, body = s.split("\t", 1)
            toks.extend(body.strip().split())
    return toks


def score_key(model, toks, key):
    text = "".join(key[t] for t in toks)
    norm = lm.norm(text, "early").replace(" ", "")
    return model.score(norm) / max(len(norm), 1), len(norm)


def main():
    n_trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    rng = random.Random(1528)
    model = lm.load("fr-1530-despatches", order=4, spaces=False)
    key = load_key()
    toks = load_tokens()
    used_signs = sorted(set(toks))

    real_score, n_chars = score_key(model, toks, key)

    # Group used non-null signs by decoded length
    by_len = {}
    for s in used_signs:
        v = key[s]
        if v:
            by_len.setdefault(len(v), []).append(s)

    null_scores = []
    for _ in range(n_trials):
        perm = dict(key)
        for length, signs in by_len.items():
            vals = [key[s] for s in signs]
            rng.shuffle(vals)
            for s, v in zip(signs, vals):
                perm[s] = v
        sc, _ = score_key(model, toks, perm)
        null_scores.append(sc)

    mean = statistics.mean(null_scores)
    sd = statistics.stdev(null_scores)
    mx = max(null_scores)
    z = (real_score - mean) / sd if sd > 0 else float("inf")
    exceed = sum(1 for sc in null_scores if sc >= real_score)
    print(f"tokens={len(toks)} chars={n_chars} types={len(used_signs)} trials={n_trials}")
    print(f"real={real_score:.4f} null_mean={mean:.4f} null_sd={sd:.4f} null_max={mx:.4f} z={z:.2f} exceed={exceed}/{n_trials}")


if __name__ == "__main__":
    main()
