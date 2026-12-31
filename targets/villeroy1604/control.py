"""Random-key permutation control for Villeroy's 2 November 1604 bare cipher (villeroy1604).

Scores key.tsv against N=2000 random keys with identical plaintext length-class structure
(values permuted within each decoded-length class; control signs and nulls fixed) using the
repo's period French character language model (fr-1600-letters, order 4, no spaces).

  python targets/villeroy1604/control.py [n_trials]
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
            sign = row["sign"].strip()
            val = row["value"].strip()
            kind = row["kind"].strip()
            kinds[sign] = kind
            key[sign] = "" if (kind in ("control", "null") or val in ("-", "?")) else val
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


def decode_with_controls(toks, key, kinds):
    out = []
    for t in toks:
        k = kinds[t]
        if k == "control":
            if t in ("DBL1", "DBL3") and out:
                out.append(out[-1])
            elif t in ("7_cross", "F_cross", "phi") and out:
                out.pop()
        elif k != "null":
            out.append(key[t])
    return "".join(out)


def score_key(model, toks, key, kinds):
    text = decode_with_controls(toks, key, kinds)
    norm = lm.norm(text, "early").replace(" ", "")
    return model.score(norm) / max(len(norm), 1), len(norm)


def main():
    n_trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    rng = random.Random(1604)
    model = lm.load("fr-1600-letters", order=4, spaces=False)
    key, kinds = load_key()
    toks = load_tokens()
    used_signs = sorted(set(t for t in toks if kinds[t] not in ("control", "null")))

    real_score, n_chars = score_key(model, toks, key, kinds)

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
        sc, _ = score_key(model, toks, perm, kinds)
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
