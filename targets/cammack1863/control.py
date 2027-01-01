#!/usr/bin/env python3
"""Genuinely external, non-circular language-model control for cammack1863.

Scores the raw mechanical output of transcription.txt under the strict Bates (1907, p. 77)
six-alphabet key against N=1,000 random per-alphabet letter permutations and N=1,000 random
global letter permutations using the repository's external English character n-gram model
(lang/lm.py: 'en-modern', trained on external English prose with zero Cammack/Bates text).
"""
import importlib.util
import json
import math
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from lang import lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("cammack1863_decode", HERE / "decode.py")
dec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dec)

LETTERS = "abcdefghijklmnopqrstuvwxyz"
N_TRIALS = 1000
SEED = 42


def extract_alpha_words():
    """Return list of alphabetic cipher words as [(glyph, alphabet_id), ...], excluding PLAIN:* and digits."""
    words = []
    for _lid, body in dec.parse_lines("transcription.txt"):
        for glyphs, _punct in dec.split_words(body):
            if len(glyphs) == 1 and glyphs[0].startswith("PLAIN:"):
                continue
            if not any(dec.GAL.get(g, -1) != 0 for g in glyphs):
                continue
            w = [(g, dec.GAL.get(g, -1)) for g in glyphs if g not in ("LIT_APOS", "LIT_Q", "N_DOL")]
            if w:
                words.append(w)
    return words


def render_with_map(words, mapping):
    out = []
    for w in words:
        chars = []
        for g, _a in w:
            c = mapping.get(g)
            if c and c.isalpha():
                chars.append(c)
        if chars:
            out.append("".join(chars))
    return " ".join(out)


def run_control():
    model = lm.load("en-modern")
    words = extract_alpha_words()

    # True mechanical text under strict p. 77 key (zero manual corrections)
    true_text = render_with_map(words, dec.G2C)
    true_score = float(model.per_char(true_text))

    # Control A: 1,000 separate random permutations of a-z inside each alphabet (1..6)
    rng_a = random.Random(SEED)
    scores_per_alph = []
    for _ in range(N_TRIALS):
        perms = {}
        for a in range(1, 7):
            shuf = list(LETTERS)
            rng_a.shuffle(shuf)
            perms[a] = dict(zip(LETTERS, shuf))
        rand_map = {}
        for g, c in dec.G2C.items():
            a = dec.GAL.get(g, -1)
            if a in perms and c in perms[a]:
                rand_map[g] = perms[a][c]
        scores_per_alph.append(float(model.per_char(render_with_map(words, rand_map))))

    # Control B: 1,000 random global permutations of a-z shared across all 6 alphabets
    rng_b = random.Random(SEED + 1)
    scores_global = []
    for _ in range(N_TRIALS):
        shuf = list(LETTERS)
        rng_b.shuffle(shuf)
        gperm = dict(zip(LETTERS, shuf))
        rand_map = {g: gperm[c] for g, c in dec.G2C.items() if c in gperm}
        scores_global.append(float(model.per_char(render_with_map(words, rand_map))))

    def summarize(scores):
        mu = statistics.mean(scores)
        sd = statistics.stdev(scores)
        z = (true_score - mu) / sd if sd > 0 else 0.0
        beat = sum(1 for s in scores if s >= true_score)
        return {
            "n_trials": len(scores),
            "mean": round(mu, 6),
            "stdev": round(sd, 6),
            "max_null": round(max(scores), 6),
            "z_score": round(z, 3),
            "null_ge_true": beat,
            "p_upper_bound": round((beat + 1) / (len(scores) + 1), 6),
        }

    return {
        "model": "en-modern",
        "seed": SEED,
        "cipher_words_scored": len(words),
        "chars_scored": len(true_text),
        "true_per_char": round(true_score, 6),
        "per_alphabet_permutation_control": summarize(scores_per_alph),
        "global_permutation_control": summarize(scores_global),
    }


def main():
    check = "--check" in sys.argv
    res = run_control()
    out_path = HERE / "control_result.json"
    rendered = json.dumps(res, indent=2) + "\n"
    if check:
        if not out_path.exists():
            print("FAIL: control_result.json missing", file=sys.stderr)
            sys.exit(1)
        prev = out_path.read_text(encoding="utf-8")
        if prev != rendered:
            print("FAIL: control_result.json does not reproduce deterministically!", file=sys.stderr)
            sys.exit(1)
        assert res["per_alphabet_permutation_control"]["null_ge_true"] == 0
        assert res["global_permutation_control"]["null_ge_true"] == 0
        print(
            f"OK cammack1863 control --check: en-modern true={res['true_per_char']:.4f} "
            f"vs per-alphabet null mean={res['per_alphabet_permutation_control']['mean']:.4f} "
            f"(z={res['per_alphabet_permutation_control']['z_score']:+.2f}, 0/{N_TRIALS} beat), "
            f"global null mean={res['global_permutation_control']['mean']:.4f} "
            f"(z={res['global_permutation_control']['z_score']:+.2f}, 0/{N_TRIALS} beat)."
        )
    else:
        out_path.write_text(rendered, encoding="utf-8")
        print(rendered)


if __name__ == "__main__":
    main()
