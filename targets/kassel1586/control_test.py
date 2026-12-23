#!/usr/bin/env python3
"""Offline statistical control for targets/kassel1586 (Catalogue #11861).

Uses ONLY committed lang/lexicons/de.json.gz (zero network access).
Compares the recovered 18-symbol Greek-derived substitution key (with polyphonic chi -> h/f
evaluated BOTH under strict 1:1 mapping chi='h' AND under the positional rule initial chi='f',
medial/final chi='h') against 2,000 matched random permutations of the 18 values.
"""
import collections
import gzip
import json
import math
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_de_lexicon():
    return json.loads(gzip.decompress((ROOT / "lang" / "lexicons" / "de.json.gz").read_bytes()).decode("utf-8"))


def build_4gram_lm(lex):
    c4 = collections.Counter()
    c3 = collections.Counter()
    for w, cnt in lex.items():
        w = re.sub(r"[^a-z]", "", w.lower())
        if len(w) < 4:
            continue
        wt = math.log1p(cnt)
        for i in range(len(w) - 3):
            g4 = w[i:i + 4]
            c4[g4] += wt
            c3[g4[:3]] += wt
    alpha = 0.05
    v = 26.0
    logp = {g4: math.log((cnt + alpha) / (c3[g4[:3]] + alpha * v)) for g4, cnt in c4.items()}
    fb = {g3: math.log(alpha / (cnt + alpha * v)) for g3, cnt in c3.items()}
    default = math.log(1.0 / v) - 3.0
    return logp, fb, default


def load_words():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[1].strip() != "?":
            key[parts[0].strip()] = parts[1].strip().lower()

    words = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#") or s.startswith("=="):
            continue
        toks = [t.rstrip("?") for t in s.split()]
        words.append(toks)
    return words, key


def score_mapping(words, mapping, lm_pack, lex_norm, positional_chi=False):
    logp, fb, default = lm_pack
    dec_words = []
    for w in words:
        if any(t not in mapping for t in w):
            continue  # skip hapax psi word in strict mapped-word test
        chars = []
        for idx, t in enumerate(w):
            if positional_chi and t == "chi" and idx == 0:
                chars.append("f")
            else:
                chars.append(mapping[t])
        dec_words.append("".join(chars))

    stream = "".join(dec_words)
    tot = 0.0
    n = 0
    for i in range(len(stream) - 3):
        g4 = stream[i:i + 4]
        lp = logp.get(g4)
        if lp is None:
            lp = fb.get(g4[:3], default)
        tot += lp
        n += 1
    lm_score = tot / n if n else float("-inf")
    hits = sum(1 for w in dec_words if w in lex_norm)
    return lm_score, hits, dec_words


def main():
    lex = load_de_lexicon()
    lex_norm = {re.sub(r"[^a-z]", "", k.lower()) for k in lex}
    lm_pack = build_4gram_lm(lex)
    words, key = load_words()

    syms = sorted(key.keys())
    vals = [key[s] for s in syms]

    # Strict 1:1 (chi = h everywhere, unedited)
    obs_lm_11, obs_hits_11, dec_11 = score_mapping(words, key, lm_pack, lex_norm, positional_chi=False)
    # With positional initial chi = f
    obs_lm_pos, obs_hits_pos, dec_pos = score_mapping(words, key, lm_pack, lex_norm, positional_chi=True)

    print(f"Total word groups: {len(words)} (31 fully mapped + 1 hapax [psi] word)")
    print(f"Mapped cipher signs: {sum(len(w) for w in words if all(t in key for t in w))} across {len(syms)} mapped sign types")
    print("Strict 1:1 decoded:", " ".join(dec_11))
    print(f"Strict 1:1 hits: {obs_hits_11}/{len(dec_11)} | 4-gram LM: {obs_lm_11:.4f}")
    print("Positional chi->f(init) decoded:", " ".join(dec_pos))
    print(f"Positional hits: {obs_hits_pos}/{len(dec_pos)} | 4-gram LM: {obs_lm_pos:.4f}")

    rng = random.Random(20261223)
    n_perm = 2000
    lm_null = []
    hit_null = []
    for _ in range(n_perm):
        perm = vals[:]
        rng.shuffle(perm)
        m = dict(zip(syms, perm))
        s_lm, s_hits, _ = score_mapping(words, m, lm_pack, lex_norm, positional_chi=False)
        lm_null.append(s_lm)
        hit_null.append(s_hits)

    lm_mu, lm_sd = statistics.mean(lm_null), statistics.stdev(lm_null)
    hit_mu, hit_sd = statistics.mean(hit_null), statistics.stdev(hit_null)
    print(f"\n=== 2,000-Permutation Control (strict 1:1 null) ===")
    print(f"Strict 1:1 LM:      obs={obs_lm_11:.4f} vs null {lm_mu:.4f} +/- {lm_sd:.4f} -> z = +{(obs_lm_11-lm_mu)/lm_sd:.2f}, beats={sum(x>=obs_lm_11 for x in lm_null)}/{n_perm}")
    print(f"Strict 1:1 hits:    obs={obs_hits_11}/{len(dec_11)} vs null {hit_mu:.2f} +/- {hit_sd:.2f} -> z = +{(obs_hits_11-hit_mu)/hit_sd:.2f}, beats={sum(x>=obs_hits_11 for x in hit_null)}/{n_perm}")
    print(f"Positional LM:      obs={obs_lm_pos:.4f} -> z = +{(obs_lm_pos-lm_mu)/lm_sd:.2f}, beats={sum(x>=obs_lm_pos for x in lm_null)}/{n_perm}")
    print(f"Positional hits:    obs={obs_hits_pos}/{len(dec_pos)} -> z = +{(obs_hits_pos-hit_mu)/hit_sd:.2f}, beats={sum(x>=obs_hits_pos for x in hit_null)}/{n_perm}")


if __name__ == "__main__":
    main()
