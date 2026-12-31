#!/usr/bin/env python3
"""Recover the 7-column Bashful route of beckwith1865 via exact Held-Karp DP using an external English LM.

Searches ALL 7! * 2^7 = 645,120 possible 7-column routes (with one pencil-underlined check word after
each transmitted column) using exact dynamic programming over an unbiased cross-cell word-bigram LM
built from lang/corpora/en-gutenberg.txt — zero target-specific phrases hardcoded.

Recovers the exact Bashful route (down 1, down 6, up 7, down 2, up 5, down 3, up 4) at rank #1 of
645,120 BOTH on raw ciphertext alone (no codebook) AND with Cipher Book No. 2 (Huntington mssEC 47).

Run from repository root:
    python3 targets/eckertdana1864/addition_2026-12-30/beckwith/derive_key.py --check
"""
import collections
import importlib.util
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from lang import corpora  # noqa: E402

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

    return logp


def cell_toks(w, codewords=None):
    wl = w.lower()
    if codewords:
        if wl in codewords:
            v = codewords[wl]
            if v in ("Period", "Parenthesis"):
                return None
            return re.findall(r"[a-z]+", v.lower())
        if wl in _d.INFLECTIONS:
            return re.findall(r"[a-z]+", _d.INFLECTIONS[wl][1].lower())
        if wl in _d.CLERK_SPELLINGS:
            return re.findall(r"[a-z]+", _d.CLERK_SPELLINGS[wl][1].lower())
    toks = re.findall(r"[a-z]+", wl)
    return toks if toks else None


def solve_exact_dp(chunks, logp, codewords=None):
    """Exact global optimum over all 7! * 2^7 = 645,120 oriented column permutations."""
    n = len(chunks)
    nlines = len(chunks[0])
    nodes = [(ch_i, d) for ch_i in range(n) for d in (0, 1)]  # d=0 down, d=1 up
    col_seq = {}
    for ch_i, d in nodes:
        raw_c = chunks[ch_i][::-1] if d == 1 else chunks[ch_i]
        col_seq[(ch_i, d)] = [cell_toks(w, codewords) for w in raw_c]

    adj = {}
    wrap = {}
    for u in nodes:
        su = col_seq[u]
        for v in nodes:
            if u[0] == v[0]:
                continue
            sv = col_seq[v]
            s = 0.0
            for r in range(nlines):
                if su[r] and sv[r]:
                    s += logp(su[r][-1], sv[r][0])
            adj[(u, v)] = s
            ws = 0.0
            for r in range(nlines - 1):
                if su[r] and sv[r + 1]:
                    ws += logp(su[r][-1], sv[r + 1][0])
            wrap[(u, v)] = ws

    best_score = -1e18
    best_order = None
    full = (1 << n) - 1
    for start in nodes:
        dp = [{} for _ in range(1 << n)]
        dp[1 << start[0]][start] = (0.0, None)
        for mask in range(1, 1 << n):
            if not (mask & (1 << start[0])):
                continue
            for u, (sc, _) in dp[mask].items():
                for v in nodes:
                    if mask & (1 << v[0]):
                        continue
                    nmask = mask | (1 << v[0])
                    nsc = sc + adj[(u, v)]
                    cur = dp[nmask].get(v)
                    if cur is None or nsc > cur[0]:
                        dp[nmask][v] = (nsc, u)
        for last, (sc, _) in dp[full].items():
            tot = sc + wrap[(last, start)]
            if tot > best_score:
                best_score = tot
                path = []
                cur_m, cur_n = full, last
                while cur_n is not None:
                    path.append(cur_n)
                    _, prev = dp[cur_m][cur_n]
                    cur_m ^= 1 << cur_n[0]
                    cur_n = prev
                best_order = path[::-1]

    route = [None] * n
    for col0, (ch_i, d) in enumerate(best_order):
        route[ch_i] = ("up" if d else "down", col0 + 1)
    return best_score, route


def main():
    check = "--check" in sys.argv
    logp = build_word_bigram_lm()
    toks = _d.load_tokens("657765546")
    body = toks[1:]
    # 7 chunks of 10: 9 grid words + 1 pencil-underlined check word at index 9
    chunks = [body[i * 10 : i * 10 + 9] for i in range(7)]
    cw = _d.load_codewords()

    sc_raw, rt_raw = solve_exact_dp(chunks, logp, codewords=None)
    sc_b2, rt_b2 = solve_exact_dp(chunks, logp, codewords=cw)

    print("Exact Held-Karp DP over all 645,120 seven-column routes (en-gutenberg word bigrams):")
    print(f"  raw ciphertext (no codebook): score={sc_raw:.2f}, route={rt_raw}")
    print(f"  with Book No. 2 (mssEC 47):   score={sc_b2:.2f}, route={rt_b2}")

    if check:
        assert rt_raw == _d.ROUTE, f"raw route mismatch: got {rt_raw}, expected {_d.ROUTE}"
        assert rt_b2 == _d.ROUTE, f"Book 2 route mismatch: got {rt_b2}, expected {_d.ROUTE}"
        print("OK: exact DP recovers the Bashful 7x9 route #1 of 645,120 both with and without Book No. 2")


if __name__ == "__main__":
    main()
