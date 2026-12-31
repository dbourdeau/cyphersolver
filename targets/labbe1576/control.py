"""Random-key permutation control for Docteur Desiderio l'Abbe's 1576-1578 cipher (labbe1576).

Scores key.tsv against N=2000 random keys preserving value-length structure (19 single-letter
codes permuted among themselves; 2 word codes 23/38 fixed or permuted by length; .7. separator
excluded) using the repository's period French character language model (fr-1600-letters,
order 4, no spaces).

  python targets/labbe1576/control.py [n_trials]
"""
import csv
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
    kinds = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            s = row["sign"].strip()
            v = row["value"].strip()
            k = row["kind"].strip()
            kinds[s] = k
            key[s] = "" if k == "separator" else v
    return key, kinds


def load_tokens():
    toks = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        _, body = s.split("\t", 1)
        toks.extend(body.strip().split())
    return toks


def score_key(model, toks, key, kinds):
    text = "".join(key[t] for t in toks if kinds[t] != "separator")
    norm = lm.norm(text, "early").replace(" ", "")
    return model.score(norm) / max(len(norm), 1), len(norm)


def main():
    n_trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    rng = random.Random(1576)
    model = lm.load("fr-1600-letters", order=4, spaces=False)
    key, kinds = load_key()
    toks = load_tokens()

    letter_signs = sorted(s for s, k in kinds.items() if k == "letter")
    letter_vals = [key[s] for s in letter_signs]

    real_score, n_chars = score_key(model, toks, key, kinds)
    null_scores = []
    for _ in range(n_trials):
        perm = list(letter_vals)
        rng.shuffle(perm)
        trial = dict(key)
        for s, v in zip(letter_signs, perm):
            trial[s] = v
        sc, _ = score_key(model, toks, trial, kinds)
        null_scores.append(sc)

    mean = statistics.mean(null_scores)
    sd = statistics.stdev(null_scores)
    best = max(null_scores)
    exceed = sum(1 for x in null_scores if x >= real_score)
    z = (real_score - mean) / sd if sd > 0 else 0.0
    p = (exceed + 1) / (n_trials + 1)

    print(f"model=fr-1600-letters order=4 spaces=False chars={n_chars} trials={n_trials}")
    print(f"real={real_score:.4f} null_mean={mean:.4f} null_sd={sd:.4f} null_max={best:.4f}")
    print(f"z={z:+.2f} exceed={exceed}/{n_trials} p<={p:.6f}")


if __name__ == "__main__":
    main()
