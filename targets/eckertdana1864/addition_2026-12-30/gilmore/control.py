#!/usr/bin/env python3
"""Statistical control for gilmore1865 using the repository's external English corpus and language model.

Scores candidate 8-column route transpositions on 362-0964 using two external scorers from lang/
with zero target-specific words or phrases hardcoded:
  1. Cross-cell word bigram log-probability built from lang/corpora/en-gutenberg.txt (~2.94M words).
  2. Companion character 5-gram score from lang/lm.py (en-modern, order 5, spaces=True).

Compares the Huntington mssEC 47 Book No. 2 route (up 6, down 7, up 2, down 1, up 8, down 5, up 3, down 4)
against 1,000 random column orders and up/down directions on the exact same 8 column chunks.

Run from repository root:
    python3 targets/eckertdana1864/addition_2026-12-30/gilmore/control.py
"""
import collections
import importlib.util
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from lang import corpora, lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("gilmore1865_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def build_word_bigram_lm():
    raw = corpora.text(["en-gutenberg"])
    words = re.findall(r"[a-z]+", raw.lower())
    unigrams = collections.Counter(words)
    bigrams = collections.Counter(zip(words, words[1:]))
    total = len(words)
    vocab = len(unigrams)

    def logp(w1, w2):
        p2 = (unigrams[w2] + 0.5) / (total + 0.5 * vocab)
        c1 = unigrams[w1]
        if c1 == 0:
            return math.log(p2)
        c12 = bigrams.get((w1, w2), 0)
        return math.log((c12 + p2) / (c1 + 1.0))

    return logp, total, vocab, len(bigrams)


def cell_words(raw, cw):
    if raw in ("[cancelled]", "govia", "ot"):
        return None
    val, is_code = _d.decode_token(raw, cw)
    if is_code and val == "Period":
        return None
    toks = re.findall(r"[a-z]+", val.lower())
    return toks if toks else None


def build_grid(chunks, route):
    grid = [[None] * 8 for _ in range(8)]
    for (direction, col1), (cells, _blind) in zip(route, chunks):
        col = col1 - 1
        ordered = list(reversed(cells)) if direction == "up" else list(cells)
        for r, w in enumerate(ordered):
            grid[r][col] = w
    return grid


def score_bigrams(grid, cw, logp):
    cells = [cell_words(w, cw) for row in grid for w in row]
    tot, cnt = 0.0, 0
    for c1, c2 in zip(cells, cells[1:]):
        if not c1 or not c2:
            continue
        tot += logp(c1[-1], c2[0])
        cnt += 1
    return tot / max(1, cnt)


def score_char_lm(grid, cw, model, scheme):
    parts = []
    for row in grid:
        for w in row:
            c = cell_words(w, cw)
            if c:
                parts.extend(c)
    return model.per_char(lm.norm(" ".join(parts), scheme, spaces=True))


def main():
    cw = _d.load_codewords()
    toks = _d.load_tokens("362-0964")
    chunks = _d.partition_362_0964(toks[2:])
    logp, total, vocab, nbi = build_word_bigram_lm()
    spec = lm.registry()[0]["en-modern"]
    scheme = spec["norm"]
    char_lm = lm.load("en-modern", order=5, spaces=True)

    true_grid = build_grid(chunks, _d.ROUTE_8)
    true_bi = score_bigrams(true_grid, cw, logp)
    true_ch = score_char_lm(true_grid, cw, char_lm, scheme)

    rng = random.Random(20261230)
    bi_null, ch_null = [], []
    N = 1000
    for _ in range(N):
        cols = list(range(1, 9))
        rng.shuffle(cols)
        route = [(rng.choice(["up", "down"]), c) for c in cols]
        g = build_grid(chunks, route)
        bi_null.append(score_bigrams(g, cw, logp))
        ch_null.append(score_char_lm(g, cw, char_lm, scheme))

    bi_mu = sum(bi_null) / N
    bi_sd = math.sqrt(sum((x - bi_mu) ** 2 for x in bi_null) / N)
    bi_z = (true_bi - bi_mu) / bi_sd
    bi_beat = sum(1 for x in bi_null if x >= true_bi)

    ch_mu = sum(ch_null) / N
    ch_sd = math.sqrt(sum((x - ch_mu) ** 2 for x in ch_null) / N)
    ch_z = (true_ch - ch_mu) / ch_sd
    ch_beat = sum(1 for x in ch_null if x >= true_ch)

    print(f"External word-bigram LM: en-gutenberg ({total:,} words, {vocab:,} types, {nbi:,} bigrams)")
    print("Companion character LM:  en-modern (order 5, spaces=True, lang/lm.py)")
    print(f"362-0964 Book No. 2 route vs {N} random 8-column routes:")
    print(f"  Word bigram LM : true={true_bi:.4f}, null={bi_mu:.4f} +/- {bi_sd:.4f}, z={bi_z:+.2f}, beats={bi_beat}/{N}")
    print(f"  Char 5-gram LM : true={true_ch:.4f}, null={ch_mu:.4f} +/- {ch_sd:.4f}, z={ch_z:+.2f}, beats={ch_beat}/{N}")


if __name__ == "__main__":
    main()
