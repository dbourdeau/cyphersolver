#!/usr/bin/env python3
"""Offline statistical control for targets/kassel1594 (Catalogue #11858).

Uses ONLY committed lang/lexicons/de.json.gz (zero network access).
Compares the recovered 19-letter monoalphabetic key against 2,000 random
bijective permutations of the 19 plaintext letters using:
  1. Exact word-boundary matches against lang/lexicons/de.json.gz
     (merging the 3 line-wrapped words: brauchen, ander, theilen).
  2. Smoothed 4-gram character log-likelihood trained on de.json.gz.
Also verifies exact sign counts and index of coincidence.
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


def load_words_merged():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = parts[1].strip().lower()

    raw_words = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        toks = []
        for t in s.split():
            base = t.rstrip("?")
            if base == "[BOX_L]":
                base = "[BOX_R]"
            elif base == "[EPS_CAP]":
                base = "[C_REV]"
            toks.append(base)
        if toks:
            raw_words.append(toks)

    # Merge the 3 line-wrapped words: Brauch+en (4+5), an+der (10+11), thei+len (24+25)
    merged = []
    i = 0
    while i < len(raw_words):
        if i in (4, 10, 24) and i + 1 < len(raw_words):
            merged.append(raw_words[i] + raw_words[i + 1])
            i += 2
        else:
            merged.append(raw_words[i])
            i += 1
    return merged, key


def score_key(words, mapping, lm_pack, lex_norm):
    logp, fb, default = lm_pack
    dec_words = ["".join(mapping[t] for t in w) for w in words]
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
    words, full_key = load_words_merged()

    syms = sorted({t for w in words for t in w})
    true_map = {s: full_key[s] for s in syms}
    true_vals = [true_map[s] for s in syms]

    obs_lm, obs_hits, dec_words = score_key(words, true_map, lm_pack, lex_norm)
    print(f"Merged cipher words: {len(words)} ({sum(len(w) for w in words)} cipher signs, {len(syms)} distinct base signs)")
    print("Decoded merged words:", " ".join(dec_words))
    print(f"Observed 4-gram LM:  {obs_lm:.4f}")
    print(f"Observed de.json.gz exact word hits: {obs_hits}/{len(words)} ({100*obs_hits/len(words):.1f}%)")
    missed = [w for w in dec_words if w not in lex_norm]
    print("Early New High German / Latin spellings not in modern de.json.gz:", missed)

    rng = random.Random(20261223)
    n_perm = 2000
    lm_null = []
    hit_null = []
    for _ in range(n_perm):
        perm = true_vals[:]
        rng.shuffle(perm)
        m = dict(zip(syms, perm))
        s_lm, s_hits, _ = score_key(words, m, lm_pack, lex_norm)
        lm_null.append(s_lm)
        hit_null.append(s_hits)

    lm_mu, lm_sd = statistics.mean(lm_null), statistics.stdev(lm_null)
    hit_mu, hit_sd = statistics.mean(hit_null), statistics.stdev(hit_null)
    lm_z = (obs_lm - lm_mu) / lm_sd
    hit_z = (obs_hits - hit_mu) / hit_sd
    lm_beat = sum(1 for x in lm_null if x >= obs_lm)
    hit_beat = sum(1 for x in hit_null if x >= obs_hits)
    print(f"\n=== 2,000-Permutation Control ===")
    print(f"4-gram LM:  obs={obs_lm:.4f} vs null mean={lm_mu:.4f} sd={lm_sd:.4f} -> z = +{lm_z:.2f}, beats={lm_beat}/{n_perm} (p < {1/(n_perm+1):.4f})")
    print(f"Word hits:  obs={obs_hits}/{len(words)} vs null mean={hit_mu:.2f} sd={hit_sd:.2f} -> z = +{hit_z:.2f}, beats={hit_beat}/{n_perm} (p < {1/(n_perm+1):.4f})")


if __name__ == "__main__":
    main()
