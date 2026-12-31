#!/usr/bin/env python3
"""Statistical control for schofield1863 using external English corpora and language models.

Scores the recovered 5-column Africa route against:
  1. All 3,840 exhaustive 5-column routes (5! column orders x 2^5 directions) on raw ciphertext alone
     (zero codewords applied) using a cross-cell word-bigram LM built from lang/corpora/en-gutenberg.txt.
  2. The same exhaustive set with the three recovered officer codewords (Asia, Abel, Arctic) applied.
  3. Companion character 5-gram score from lang/lm.py (en-modern, order 5, spaces=True).
  4. 900 random routes (300 each at 4, 6, 7 columns) dividing the body stream.

Run from repository root:
    python3 targets/schofield1863/control.py
"""
import collections
import importlib.util
import itertools
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import corpora, lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("schofield1863_decode", str(HERE / "decode.py"))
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


def cell_words(token, codewords=None):
    if token is None:
        return None
    wl = token.lower()
    if codewords and wl in codewords:
        return re.findall(r"[a-z]+", codewords[wl].lower())
    toks = re.findall(r"[a-z]+", wl)
    return toks if toks else None


def score_grid_bigrams(grid, logp, codewords=None):
    cells = [cell_words(w, codewords) for row in grid for w in row if w is not None]
    tot = 0.0
    cnt = 0
    for c1, c2 in zip(cells, cells[1:]):
        if not c1 or not c2:
            continue
        tot += logp(c1[-1], c2[0])
        cnt += 1
    return tot / max(1, cnt)


def score_grid_char_lm(grid, model, scheme, codewords=None):
    parts = []
    for row in grid:
        for w in row:
            cw = cell_words(w, codewords)
            if cw:
                parts.extend(cw)
    return model.per_char(lm.norm(" ".join(parts), scheme, spaces=True))


def decode_5x13(chunks, route):
    grid = [[None] * 5 for _ in range(13)]
    for ch, (d, c1) in zip(chunks, route):
        col = c1 - 1
        seq = ch[1:][::-1] if d == "up" else ch[:13]
        for r in range(13):
            grid[r][col] = seq[r]
    return grid


def decode_generic(body, ncols, route):
    stride = (len(body) + ncols - 1) // ncols
    nlines = stride - 1
    grid = [[None] * ncols for _ in range(nlines)]
    for i, (d, c1) in enumerate(route):
        col = c1 - 1
        ch = body[i * stride : (i + 1) * stride]
        if len(ch) < stride:
            ch = ch + [None] * (stride - len(ch))
        seq = ch[1:][::-1] if d == "up" else ch[:nlines]
        for r in range(nlines):
            grid[r][col] = seq[r]
    return grid


def main():
    logp, n_words, n_vocab, n_bigrams = build_word_bigram_lm()
    spec = lm.registry()[0]["en-modern"]
    scheme = spec["norm"]
    char_lm = lm.load("en-modern", order=5, spaces=True)

    toks = _d.load_tokens("657753670")
    body = toks[1:]
    chunks = [body[0:14], body[14:28], body[28:42], body[42:56], body[56:69] + [None]]
    cw = _d.load_codewords()
    true_route = _d.ROUTE

    print(f"External word-bigram LM: en-gutenberg ({n_words:,} words, {n_vocab:,} types, {n_bigrams:,} bigrams)")
    print("Companion character LM:  en-modern (order 5, spaces=True, lang/lm.py)")
    print()

    for label, mapping in [("raw ciphertext (no codewords)", None), ("with 3 officer codewords", cw)]:
        scores_bg = []
        scores_ch = []
        r_bg = r_ch = None
        for perm in itertools.permutations([1, 2, 3, 4, 5]):
            for dirs in itertools.product(("up", "down"), repeat=5):
                rt = list(zip(dirs, perm))
                g = decode_5x13(chunks, rt)
                sb = score_grid_bigrams(g, logp, mapping)
                sc = score_grid_char_lm(g, char_lm, scheme, mapping)
                scores_bg.append(sb)
                scores_ch.append(sc)
                if rt == true_route:
                    r_bg, r_ch = sb, sc
        mu_b = sum(scores_bg) / len(scores_bg)
        sd_b = math.sqrt(sum((x - mu_b) ** 2 for x in scores_bg) / len(scores_bg))
        z_b = (r_bg - mu_b) / sd_b
        beats_b = sum(1 for x in scores_bg if x > r_bg)

        mu_c = sum(scores_ch) / len(scores_ch)
        sd_c = math.sqrt(sum((x - mu_c) ** 2 for x in scores_ch) / len(scores_ch))
        z_c = (r_ch - mu_c) / sd_c
        print(
            f"657753670 [{label}] (exhaustive 3,840 5-col routes): "
            f"word_bg real={r_bg:.4f}, null={mu_b:.4f}+/-{sd_b:.4f}, max={max(scores_bg):.4f}, "
            f"z={z_b:.2f}, strictly_higher={beats_b}/3840 (only vertical row-mirror) | "
            f"char_o5 z={z_c:.2f}"
        )

    rng = random.Random(18630810)
    alt_best = float("-inf")
    alt_nc = None
    for anc in (4, 6, 7):
        cols = list(range(1, anc + 1))
        for _ in range(300):
            p = cols[:]
            rng.shuffle(p)
            ds = [rng.choice(("up", "down")) for _ in range(anc)]
            sb = score_grid_bigrams(decode_generic(body, anc, list(zip(ds, p))), logp, None)
            if sb > alt_best:
                alt_best = sb
                alt_nc = anc
    print(f"Alternative column counts (4, 6, 7 cols; 300 random routes each): best word_bg={alt_best:.4f} ({alt_nc} cols)")


if __name__ == "__main__":
    main()
