#!/usr/bin/env python3
"""Statistical control for eckert1862/addition_2026-12-30 (Fort Monroe Book No. 1 telegrams) using the repository's external English corpus and language model.

Scores each candidate route transposition using two external scorers from lang/ with zero target-specific
phrases hardcoded:
  1. Cross-cell word bigram log-probability built directly from lang/corpora/en-gutenberg.txt (the exact
     Project Gutenberg corpus underlying en-modern, ~2.94M words) — directly tests word-to-word transitions
     across cell boundaries, which are the transitions permuted by a whole-word route cipher.
  2. Companion character 5-gram score from lang/lm.py (en-modern, order 5, spaces=True).

Compares the Huntington mssEC 43 Book No. 1 route for each telegram against:
  - 1,000 random column orders and up/down directions at the indicator's grid size, and
  - 200 random routes at every other valid candidate grid size (ncols >= 4, nlines >= 2, ncols*(nlines+1) == len(body)).

Run from repository root:
    python3 targets/eckert1862/addition_2026-12-30/control.py
"""
import collections
import importlib.util
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from lang import corpora, lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("sheldon1865_decode", str(HERE / "decode.py"))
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


def cell_words(token, codewords):
    wl = token.lower()
    if wl in codewords:
        val = codewords[wl]
        if val in ("Period", "Signature"):
            return None
        return re.findall(r"[a-z]+", val.lower())
    if wl in _d.INFLECTIONS:
        return re.findall(r"[a-z]+", _d.INFLECTIONS[wl][1].lower())
    if wl in _d.CLERK_SPELLINGS:
        return re.findall(r"[a-z]+", _d.CLERK_SPELLINGS[wl][1].lower())
    return re.findall(r"[a-z]+", wl)


def score_grid_bigrams(grid, codewords, logp):
    cells = [cell_words(w, codewords) for row in grid for w in row]
    tot = 0.0
    cnt = 0
    for c1, c2 in zip(cells, cells[1:]):
        if not c1 or not c2:
            continue
        tot += logp(c1[-1], c2[0])
        cnt += 1
    return tot / max(1, cnt)


def score_grid_char_lm(grid, codewords, model, scheme):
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

    cw = _d.load_codewords()
    rng = random.Random(18650515)

    print(f"External word-bigram LM: en-gutenberg ({n_words:,} words, {n_vocab:,} types, {n_bigrams:,} bigrams)")
    print("Companion character LM:  en-modern (order 5, spaces=True, lang/lm.py)")
    print()

    total_real_bg = 0.0
    null_totals_bg = [0.0] * 1000
    total_real_ch = 0.0
    null_totals_ch = [0.0] * 1000

    for doc_id in _d.DOCS:
        toks = _d.load_tokens(doc_id)
        indicator = toks[0].lower()
        body = toks[1:]
        ncols, nlines, real_route = _d.ROUTES[indicator]
        real_grid = decode_with_route(body, ncols, nlines, real_route)
        r_bg = score_grid_bigrams(real_grid, cw, logp)
        r_ch = score_grid_char_lm(real_grid, cw, char_lm, scheme)
        total_real_bg += r_bg
        total_real_ch += r_ch

        null_bg = []
        null_ch = []
        cols = list(range(1, ncols + 1))
        for i in range(1000):
            perm = cols[:]
            rng.shuffle(perm)
            dirs = [rng.choice(("up", "down")) for _ in range(ncols)]
            g = decode_with_route(body, ncols, nlines, list(zip(dirs, perm)))
            sb = score_grid_bigrams(g, cw, logp)
            sc = score_grid_char_lm(g, cw, char_lm, scheme)
            null_bg.append(sb)
            null_ch.append(sc)
            null_totals_bg[i] += sb
            null_totals_ch[i] += sc

        # Check alternative valid grid sizes dividing len(body)
        alt_best = float("-inf")
        alt_shape = None
        L = len(body)
        for anc in range(4, 15):
            if L % anc != 0:
                continue
            anl = L // anc - 1
            if anl < 2 or (anc == ncols and anl == nlines):
                continue
            acols = list(range(1, anc + 1))
            for _ in range(200):
                perm = acols[:]
                rng.shuffle(perm)
                dirs = [rng.choice(("up", "down")) for _ in range(anc)]
                sb = score_grid_bigrams(decode_with_route(body, anc, anl, list(zip(dirs, perm))), cw, logp)
                if sb > alt_best:
                    alt_best = sb
                    alt_shape = (anc, anl)

        mu_b = sum(null_bg) / len(null_bg)
        sd_b = math.sqrt(sum((x - mu_b) ** 2 for x in null_bg) / len(null_bg))
        z_b = (r_bg - mu_b) / sd_b if sd_b > 0 else float("inf")
        beats_b = sum(1 for x in null_bg if x >= r_bg)

        mu_c = sum(null_ch) / len(null_ch)
        sd_c = math.sqrt(sum((x - mu_c) ** 2 for x in null_ch) / len(null_ch))
        z_c = (r_ch - mu_c) / sd_c if sd_c > 0 else float("inf")

        alt_str = f", alt-grid best={alt_best:.4f} ({alt_shape[0]}x{alt_shape[1]})" if alt_shape else ""
        print(
            f"{doc_id} ({ncols}x{nlines}): word_bg real={r_bg:.4f}, null={mu_b:.4f}+/-{sd_b:.4f}, "
            f"max={max(null_bg):.4f}, z={z_b:.2f}, beats={beats_b}/1000{alt_str} | "
            f"char_o5 z={z_c:.2f}"
        )

    mu_all = sum(null_totals_bg) / len(null_totals_bg)
    sd_all = math.sqrt(sum((x - mu_all) ** 2 for x in null_totals_bg) / len(null_totals_bg))
    z_all = (total_real_bg - mu_all) / sd_all if sd_all > 0 else float("inf")
    beats_all = sum(1 for x in null_totals_bg if x >= total_real_bg)

    mu_ac = sum(null_totals_ch) / len(null_totals_ch)
    sd_ac = math.sqrt(sum((x - mu_ac) ** 2 for x in null_totals_ch) / len(null_totals_ch))
    z_ac = (total_real_ch - mu_ac) / sd_ac if sd_ac > 0 else float("inf")

    print()
    print(
        f"COMBINED (all 3): word_bg real={total_real_bg:.4f}, null={mu_all:.4f}+/-{sd_all:.4f}, "
        f"max={max(null_totals_bg):.4f}, z={z_all:.2f}, beats={beats_all}/1000 | "
        f"char_o5 z={z_ac:.2f}"
    )


if __name__ == "__main__":
    main()
