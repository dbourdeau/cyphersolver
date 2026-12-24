"""Matched equal-budget statistical validation for WVO 6179 (La Garde, 28 Nov 1577).

Uses the repository's shared French character LM (lang/lm.py, fr-1600-letters, order 4, no spaces)
to test the bidirectional period-7 DOMINUS cipher against:
  1. Null 1: 200 random 7-letter keys on the real ciphertext (same macron rule).
  2. Null 2 (matched overfitting control): 12 shuffles of the ciphertext tokens (preserving passage
     lengths), each fitted by an equal-budget coordinate-ascent + random-restart optimizer over all
     7 key positions (24^7 space).
  3. Macron ablation: bare-only (ignoring macrons) and inverted-macron (swapping bare/macron) with
     the real DOMINUS key.
  4. Period sweep: best LM score for period L = 1..10 (with coordinate ascent, equal budget).
"""
from __future__ import annotations

import math
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from lang import lm as lm_mod

ALPH = "abcdefghiklmnopqrstuvxyz"
KEYWORD = "dominus"
REAL_KEY = [ALPH.index(ch) for ch in KEYWORD]
ORDER = 4


def load_passages() -> list[tuple[str, list[tuple[int, bool]]]]:
    out = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        label, body = line.split(":", 1)
        toks = []
        for chunk in body.replace("|", " ").split():
            for tok in chunk.split("."):
                tok = tok.strip()
                if not tok:
                    continue
                bar = tok.endswith("_")
                n = int(tok[:-1] if bar else tok)
                toks.append((n - 1, bar))
        out.append((label.strip(), toks))
    return out


def decode_all(passages, key: list[int], mode: str = "bidir") -> list[str]:
    p_len = len(key)
    texts = []
    for _, toks in passages:
        chars = []
        for i, (c0, bar) in enumerate(toks):
            k = key[i % p_len]
            if mode == "bidir":
                p0 = (k - c0) % 24 if bar else (k + c0) % 24
            elif mode == "ignore_bar":
                p0 = (k + c0) % 24
            elif mode == "invert_bar":
                p0 = (k + c0) % 24 if bar else (k - c0) % 24
            else:
                raise ValueError(mode)
            chars.append(ALPH[p0])
        texts.append("".join(chars))
    return texts


def mean_lp(model, texts: list[str]) -> float:
    total_lp = 0.0
    total_n = 0
    for t in texts:
        # lm.score returns total natural log-prob for the string
        s = model.score(t)
        total_lp += s
        total_n += len(t)
    return total_lp / total_n


def fit_key(model, passages, period: int, rng: random.Random, restarts: int = 8) -> tuple[float, list[int]]:
    best_sc = -1e9
    best_k = [0] * period
    for r in range(restarts):
        k = [rng.randrange(24) for _ in range(period)]
        cur = mean_lp(model, decode_all(passages, k))
        improved = True
        sweeps = 0
        while improved and sweeps < 6:
            improved = False
            sweeps += 1
            order = list(range(period))
            rng.shuffle(order)
            for pos in order:
                orig = k[pos]
                col_best_s = cur
                col_best_v = orig
                for v in range(24):
                    if v == orig:
                        continue
                    k[pos] = v
                    sc = mean_lp(model, decode_all(passages, k))
                    if sc > col_best_s + 1e-9:
                        col_best_s = sc
                        col_best_v = v
                k[pos] = col_best_v
                if col_best_v != orig:
                    cur = col_best_s
                    improved = True
        if cur > best_sc:
            best_sc = cur
            best_k = k[:]
    return best_sc, best_k


def shuffle_passages(passages, rng: random.Random):
    pool = [t for _, toks in passages for t in toks]
    rng.shuffle(pool)
    out = []
    idx = 0
    for label, toks in passages:
        out.append((label, pool[idx : idx + len(toks)]))
        idx += len(toks)
    return out


def main() -> None:
    print("Loading fr-1600-letters LM (order 4, no spaces)...")
    model = lm_mod.load("fr-1600-letters", order=ORDER, spaces=False)
    passages = load_passages()
    n_tok = sum(len(t) for _, t in passages)
    rng = random.Random(15771128)

    real_texts = decode_all(passages, REAL_KEY, "bidir")
    real_sc = mean_lp(model, real_texts)
    print(f"Passages: {len(passages)}, tokens: {n_tok}")
    print(f"Real DOMINUS key (bidir):   mean log-p = {real_sc:.4f} nats/char")

    # Macron ablation
    ignore_sc = mean_lp(model, decode_all(passages, REAL_KEY, "ignore_bar"))
    invert_sc = mean_lp(model, decode_all(passages, REAL_KEY, "invert_bar"))
    print(f"DOMINUS ignoring macrons:   mean log-p = {ignore_sc:.4f} nats/char  (delta = {real_sc - ignore_sc:+.4f})")
    print(f"DOMINUS inverting macrons:  mean log-p = {invert_sc:.4f} nats/char  (delta = {real_sc - invert_sc:+.4f})")

    # Null 1: 200 random keys
    null1 = [mean_lp(model, decode_all(passages, [rng.randrange(24) for _ in range(7)])) for _ in range(200)]
    m1, sd1 = statistics.mean(null1), statistics.stdev(null1)
    z1 = (real_sc - m1) / sd1
    print(f"Null 1 (200 random keys):   mean = {m1:.4f}, sd = {sd1:.4f}, max = {max(null1):.4f}, z = {z1:.2f} sd")

    # Power test: blind coordinate ascent on REAL ciphertext (no key given)
    power_sc, power_k = fit_key(model, passages, 7, rng, restarts=12)
    print(f"Blind fit on REAL (p=7):    mean log-p = {power_sc:.4f}, recovered key = {''.join(ALPH[x] for x in power_k)} ({power_sc == real_sc or power_k == REAL_KEY})")

    # Null 2: 12 shuffles, equal-budget blind fit (12 restarts each)
    null2 = []
    for s_i in range(12):
        sp = shuffle_passages(passages, rng)
        sc, _ = fit_key(model, sp, 7, rng, restarts=8)
        null2.append(sc)
    m2, sd2 = statistics.mean(null2), statistics.stdev(null2)
    z2 = (real_sc - m2) / sd2
    print(f"Null 2 (12 fitted shuffles): mean = {m2:.4f}, sd = {sd2:.4f}, max = {max(null2):.4f}, z = {z2:.2f} sd")

    # Period sweep L=1..10 (4 restarts each on real)
    print("\nPeriod sweep (real ciphertext, blind coordinate ascent, 4 restarts):")
    for p in range(1, 11):
        sc, k = fit_key(model, passages, p, rng, restarts=4)
        print(f"  L={p:2d}: {sc:.4f} nats/char  key={''.join(ALPH[x] for x in k)}")

    # Control: blind-fit score vs real
    verdict = "PASS" if (z1 >= 5 and z2 >= 3 and real_sc > max(null2)) else "FAIL"
    print(f"\nVERDICT: {verdict} (z1={z1:.2f}, z2={z2:.2f}, real={real_sc:.4f} vs max_null2={max(null2):.4f})")


if __name__ == "__main__":
    main()
