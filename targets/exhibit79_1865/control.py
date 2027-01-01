#!/usr/bin/env python3
"""Matched permutation control for Exhibit 79 (exhibit79_1865).

Tests the 15 enciphered symbol-to-letter mappings (digits 1-8 and symbols +, .., ..., :., :', :, ;)
against 10,000 random permutations of those 15 plaintext letters, holding the 10 unenciphered
plain consonants (b, g, p, q, r, s, t, v, w, x) and the 2 occasional plain variants (j, l; 9 tokens)
fixed, scored by the repository's external en-modern order-4 character language model (lang/lm.py)
and external English lexicon (lang/lexicons/en.json.gz).
"""
import gzip
import json
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as dec_mod


def find_repo_root():
    for p in [HERE, *HERE.parents]:
        if (p / "lang" / "lm.py").exists():
            return p
    raise FileNotFoundError("Cannot locate repo lang/lm.py")


def load_cipher_words():
    rows = dec_mod.parse_transcription()
    words = []
    holes = 0
    for _, ws in rows:
        for w in ws:
            if w == "[STRUCK]" or w.startswith("[PLAIN:"):
                continue
            toks = [t for t in w.split() if t != "-"]
            if "[BLOT]" in toks:
                holes += 1
                continue
            words.append([t.lower() if t in ("W", "J", "P", "G", "R") else t for t in toks])
    return words, holes


def main():
    root = find_repo_root()
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    from lang import lm

    model = lm.load("en-modern", order=4, spaces=True)
    lex_path = root / "lang" / "lexicons" / "en.json.gz"
    with gzip.open(lex_path, "rt", encoding="utf-8") as fh:
        en_lex = set(json.load(fh).keys())

    key = dec_mod.load_key()
    words, holes = load_cipher_words()
    enc_syms = ["1", "2", "3", "4", "5", "6", "7", "8", "+", "..", "...", ":.", ":'", ":", ";"]
    enc_vals = [key[s] for s in enc_syms]

    def score_key(mp):
        decoded = ["".join(mp[t] for t in toks) for toks in words]
        lm_score = model.per_char(" ".join(decoded))
        # en.json.gz uses 'early' normalization (j->i, v->u)
        lex_hits = sum(1 for w in decoded if w.replace("j", "i").replace("v", "u") in en_lex)
        return lm_score, lex_hits

    real_lm, real_lex = score_key(key)

    rng = random.Random(18650415)
    n_trials = 10000
    rand_lm = []
    rand_lex = []
    ge_lm = 0
    ge_lex = 0
    for _ in range(n_trials):
        perm = enc_vals[:]
        rng.shuffle(perm)
        k2 = dict(key)
        for s, v in zip(enc_syms, perm):
            k2[s] = v
        sc, hits = score_key(k2)
        rand_lm.append(sc)
        rand_lex.append(hits)
        if sc >= real_lm:
            ge_lm += 1
        if hits >= real_lex:
            ge_lex += 1

    mean_lm, sd_lm = statistics.mean(rand_lm), statistics.stdev(rand_lm)
    mean_lx, sd_lx = statistics.mean(rand_lex), statistics.stdev(rand_lex)
    z_lm = (real_lm - mean_lm) / sd_lm if sd_lm else float("inf")
    z_lx = (real_lex - mean_lx) / sd_lx if sd_lx else float("inf")
    p_lm = (ge_lm + 1) / (n_trials + 1)
    p_lx = (ge_lex + 1) / (n_trials + 1)

    print(f"Cipher words tested (excluding {holes} blotted holes): {len(words)}")
    print(
        f"en-modern order-4 LM (lang/lm.py): real = {real_lm:.4f}/char | "
        f"null mean = {mean_lm:.4f}, sd = {sd_lm:.4f}, max = {max(rand_lm):.4f}, "
        f"z = {z_lm:.2f}, >= real: {ge_lm}/{n_trials}, p <= {p_lm:.5f}"
    )
    print(
        f"English lexicon hits (lang/lexicons/en.json.gz): real = {real_lex}/{len(words)} ({real_lex/len(words):.3f}) | "
        f"null mean = {mean_lx:.2f}, sd = {sd_lx:.2f}, max = {max(rand_lex)}, "
        f"z = {z_lx:.2f}, >= real: {ge_lex}/{n_trials}, p <= {p_lx:.5f}"
    )


if __name__ == "__main__":
    main()
