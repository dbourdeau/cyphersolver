"""Random-key permutation control for Montholon's 1589 Vieuville-Nevers cipher (montholon1589).

Scores key.tsv against N=2000 random keys with identical plaintext length-class structure
(values permuted within each decoded-length class; open codes omitted) using the repo's
period French character language model (fr-1600-letters, order 4, no spaces).

  python targets/montholon1589/control.py [n_trials]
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
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            val = row["value"].strip()
            kind = row["kind"].strip()
            key[sign] = "" if (val in ("-", "?") or kind == "open") else val
    return key


def load_tokens():
    toks = []
    for name in ("transcription_1589oct30.txt", "transcription_1589nov08.txt", "transcription_1589nov.txt"):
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
    rng = random.Random(1589)
    model = lm.load("fr-1600-letters", order=4, spaces=False)
    key = load_key()
    toks = load_tokens()
    used_signs = sorted(set(toks))

    real_score, n_chars = score_key(model, toks, key)

    by_len = {}
    for s in used_signs:
        v = key[s]
        if v:
            by_len.setdefault(len(lm.norm(v, "early").replace(" ", "")), []).append(s)

    null_scores = []
    for _ in range(n_trials):
        perm = dict(key)
        for _, signs in by_len.items():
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
