#!/usr/bin/env python3
"""Statistical control for beckwith1865 using the repository's external English corpus and language model.

Scores the recovered 7-column Bashful route (down 1, down 6, up 7, down 2, up 5, down 3, up 4) using two
external scorers from lang/ with zero target-specific phrases hardcoded:
  1. Cross-cell word-bigram log-probability built directly from lang/corpora/en-gutenberg.txt.
  2. Companion character 5-gram score from lang/lm.py (en-modern, order 5, spaces=True).

Tests the route against 1,000 random 7x9 routes (both on raw ciphertext alone and with Book No. 2
mssEC 47 applied) plus 200 random routes at every other valid candidate grid size dividing 70
(ncols = 5, nlines = 13; ncols = 10, nlines = 6; ncols = 14, nlines = 4).

Run from repository root:
    python3 targets/eckertdana1864/addition_2026-12-30/beckwith/control.py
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

_spec = importlib.util.spec_from_file_location("beckwith1865_decode", str(HERE / "decode.py"))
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
    wl = token.lower()
    if codewords:
        if wl in codewords:
            val = codewords[wl]
            if val in ("Period", "Parenthesis"):
                return None
            return re.findall(r"[a-z]+", val.lower())
        if wl in _d.INFLECTIONS:
            return re.findall(r"[a-z]+", _d.INFLECTIONS[wl][1].lower())
        if wl in _d.CLERK_SPELLINGS:
            return re.findall(r"[a-z]+", _d.CLERK_SPELLINGS[wl][1].lower())
    toks = re.findall(r"[a-z]+", wl)
    return toks if toks else None


def score_grid_bigrams(grid, logp, codewords=None):
    cells = [cell_words(w, codewords) for row in grid for w in row]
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


def decode_with_route(body, ncols, nlines, route):
    grid = [[None] * ncols for _ in range(nlines)]
    pos = 0
    for direction, col1 in route:
        col = col1 - 1
        chunk = body[pos : pos + nlines + 1]
        pos += nlines + 1
        col_words = chunk[:nlines]
        if direction == "up":
            col_words = col_words[::-1]
        for r in range(nlines):
            grid[r][col] = col_words[r]
    return grid


def main():
    logp, n_words, n_vocab, n_bigrams = build_word_bigram_lm()
    spec = lm.registry()[0]["en-modern"]
    scheme = spec["norm"]
    char_lm = lm.load("en-modern", order=5, spaces=True)

    toks = _d.load_tokens("657765546")
    body = toks[1:]
    cw = _d.load_codewords()
    rng = random.Random(18650203)

    print(f"External word-bigram LM: en-gutenberg ({n_words:,} words, {n_vocab:,} types, {n_bigrams:,} bigrams)")
    print("Companion character LM:  en-modern (order 5, spaces=True, lang/lm.py)")
    print()

    real_grid = decode_with_route(body, 7, 9, _d.ROUTE)
    for label, mapping in [("raw ciphertext (no Book 2)", None), ("with Book No. 2 (mssEC 47)", cw)]:
        r_bg = score_grid_bigrams(real_grid, logp, mapping)
        r_ch = score_grid_char_lm(real_grid, char_lm, scheme, mapping)

        null_bg = []
        null_ch = []
        cols = [1, 2, 3, 4, 5, 6, 7]
        for _ in range(1000):
            perm = cols[:]
            rng.shuffle(perm)
            dirs = [rng.choice(("up", "down")) for _ in range(7)]
            g = decode_with_route(body, 7, 9, list(zip(dirs, perm)))
            null_bg.append(score_grid_bigrams(g, logp, mapping))
            null_ch.append(score_grid_char_lm(g, char_lm, scheme, mapping))

        mu_b = sum(null_bg) / len(null_bg)
        sd_b = math.sqrt(sum((x - mu_b) ** 2 for x in null_bg) / len(null_bg))
        z_b = (r_bg - mu_b) / sd_b
        beats_b = sum(1 for x in null_bg if x >= r_bg)

        mu_c = sum(null_ch) / len(null_ch)
        sd_c = math.sqrt(sum((x - mu_c) ** 2 for x in null_ch) / len(null_ch))
        z_c = (r_ch - mu_c) / sd_c
        beats_c = sum(1 for x in null_ch if x >= r_ch)

        alt_best = float("-inf")
        alt_shape = None
        L = len(body)
        for anc in range(4, 15):
            if L % anc != 0:
                continue
            anl = L // anc - 1
            if anl < 2 or (anc == 7 and anl == 9):
                continue
            acols = list(range(1, anc + 1))
            for _ in range(200):
                p = acols[:]
                rng.shuffle(p)
                ds = [rng.choice(("up", "down")) for _ in range(anc)]
                sb = score_grid_bigrams(decode_with_route(body, anc, anl, list(zip(ds, p))), logp, mapping)
                if sb > alt_best:
                    alt_best = sb
                    alt_shape = (anc, anl)

        alt_str = f", alt-grid best={alt_best:.4f} ({alt_shape[0]}x{alt_shape[1]})" if alt_shape else ""
        print(
            f"657765546 [{label}] (7x9): word_bg real={r_bg:.4f}, null={mu_b:.4f}+/-{sd_b:.4f}, "
            f"max={max(null_bg):.4f}, z={z_b:.2f}, beats={beats_b}/1000{alt_str} | "
            f"char_o5 z={z_c:.2f} (beats={beats_c}/1000)"
        )


if __name__ == "__main__":
    main()
