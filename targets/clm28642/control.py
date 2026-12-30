#!/usr/bin/env python3
"""Fixed-plain 10-sign permutation control for Munich, BSB, Clm 28642 (f. Xr).

Because validation.tsv includes unenciphered plain Latin letters (plain_*) so
docs/_validate.py can score complete word strings, permuting plain_* inflates
null z-scores. This script holds every clear Latin letter fixed and permutes
ONLY the 10 geometric cipher signs over {a, b, d, e, i, l, o, p, s, u} under
the repository's la-letters 4-gram model (order 4, no spaces).

    python3 targets/clm28642/control.py [n_trials]
"""
import math
import pathlib
import random
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lang import lm  # noqa: E402


def load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if line.strip():
            cols = line.split("\t")
            key[cols[0]] = cols[1]
    return key


def load_validation_pairs():
    toks, vals = [], []
    for line in (HERE / "validation.tsv").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        tok, val = s.split("\t")
        toks.append(tok)
        vals.append(val)
    return toks, vals


def main():
    n_trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    key = load_key()
    toks, vals = load_validation_pairs()
    signs = list(key.keys())
    plain_pool = [key[s] for s in signs]

    model = lm.load("la-letters", order=4, spaces=False)

    def score_mapping(mapping):
        text = "".join(mapping[t] if t in mapping else v for t, v in zip(toks, vals))
        x = model.encode(lm.norm(text, "latin", spaces=False))
        tot = float(model.score_idx(x))
        k = len(x) - 4 + 1
        return tot, tot / k

    real_tot, real_pc = score_mapping(key)
    rng = random.Random(28642)
    null_tots = []
    null_pcs = []
    exceed = 0
    for _ in range(n_trials):
        perm = list(plain_pool)
        rng.shuffle(perm)
        m = dict(zip(signs, perm))
        tot, pc = score_mapping(m)
        null_tots.append(tot)
        null_pcs.append(pc)
        if pc >= real_pc:
            exceed += 1

    mean_tot = sum(null_tots) / n_trials
    sd_tot = math.sqrt(sum((x - mean_tot) ** 2 for x in null_tots) / n_trials)
    max_tot = max(null_tots)
    mean_pc = sum(null_pcs) / n_trials
    sd_pc = math.sqrt(sum((x - mean_pc) ** 2 for x in null_pcs) / n_trials)
    max_pc = max(null_pcs)
    z = (real_pc - mean_pc) / sd_pc if sd_pc > 0 else 0.0

    cipher_tok_count = sum(1 for t in toks if t in key)
    print(f"clm28642 fixed-plain 10-sign control (la-letters, n={n_trials}, {len(toks)} tokens, {cipher_tok_count} geometric signs):")
    print(f"  per-char : real={real_pc:.4f}, null mean={mean_pc:.4f}, sd={sd_pc:.4f}, max={max_pc:.4f}, z={z:.2f}, exceed={exceed}/{n_trials}")
    print(f"  total    : real={real_tot:.2f}, null mean={mean_tot:.2f}, sd={sd_tot:.2f}, max={max_tot:.2f}, z={z:.2f}, exceed={exceed}/{n_trials}")
    sys.exit(0 if (z >= 5.0 and exceed == 0) else 1)


if __name__ == "__main__":
    main()
