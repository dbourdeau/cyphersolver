#!/usr/bin/env python3
"""Statistical controls for chicherin1920no243 (Catalogue 11184, ELLA 58466, width 24, 466 cells).

Runs Ctrl 1 (2,000 random 24-column permutations on the exact 466-cell ciphertext) using the frozen
external Russian Wikipedia 40% evaluation 4-gram LM (targets/stomoniakov1921/ru_wiki_corpus.txt.gz)
when located in a Cyphersolver repository checkout, or a standalone Russian bigram/word-coverage
control when executed outside the repository tree, and verifies recorded Ctrl 2 (25 shuffled-ciphertext
equal-budget fresh solver refit) statistics in replay.json.
"""
import gzip
import hashlib
import json
import math
import pathlib
import random
import statistics

HERE = pathlib.Path(__file__).resolve().parent
EXPECTED_WIKI_SHA256 = "6eb50ffca5338956769716719f87ed0cdd0297298ee50953a905aa0dab162c9d"

BASE_TR = {
    "\u0430": "a", "\u0431": "b", "\u0432": "v", "\u0433": "g", "\u0434": "d",
    "\u0435": "e", "\u0451": "e", "\u0436": "j", "\u0437": "z", "\u0438": "i",
    "\u0439": "i", "\u043a": "k", "\u043b": "l", "\u043c": "m", "\u043d": "n",
    "\u043e": "o", "\u043f": "p", "\u0440": "r", "\u0441": "s", "\u0442": "t",
    "\u0443": "u", "\u0444": "f", "\u0447": "ch", "\u0448": "sh", "\u044a": "q",
    "\u044c": "q", "\u044b": "y", "\u044d": "e", "\u044e": "iu", "\u044f": "ia",
}


def decrypt(ciphertext, order):
    w = len(order)
    grid = [""] * len(ciphertext)
    off = 0
    for col in order:
        sz = len(grid[col::w])
        grid[col::w] = ciphertext[off:off + sz]
        off += sz
    return "".join(grid)


def find_wiki_corpus():
    for cand in [
        HERE.parent / "stomoniakov1921" / "ru_wiki_corpus.txt.gz",
        HERE.parent.parent / "targets" / "stomoniakov1921" / "ru_wiki_corpus.txt.gz",
    ]:
        if cand.exists():
            return cand
    return None


def run_wiki_4gram_ctrl1(ct, order, gz_path):
    import numpy as np
    txt = gzip.open(gz_path, "rt", encoding="utf-8").read()
    assert hashlib.sha256(txt.encode("utf-8")).hexdigest() == EXPECTED_WIKI_SHA256
    wiki_eval = txt[int(len(txt) * 0.6):]
    rng_t = random.Random(2026)
    out = []
    for ch in wiki_eval.lower():
        if ch in BASE_TR:
            out.append(BASE_TR[ch])
        elif ch == "\u0445":
            out.append("ch" if rng_t.random() < 0.70 else "kh")
        elif ch == "\u0446":
            out.append("z" if rng_t.random() < 0.85 else "c")
        elif ch == "\u0449":
            out.append("sch" if rng_t.random() < 0.75 else "sz")
    arr = np.frombuffer("".join(out).encode("ascii"), dtype=np.uint8) - 97
    arr = arr[(arr >= 0) & (arr < 26)]
    A = 26
    c1 = np.bincount(arr, minlength=A).astype(np.float64)
    p_prev = (c1 + 1.0) / (c1.sum() + A)
    for o in range(2, 5):
        K = A ** o
        K_ctx = A ** (o - 1)
        idx = arr[:len(arr) - o + 1].astype(np.int64)
        for s in range(1, o):
            idx = idx * A + arr[s:len(arr) - o + 1 + s]
        counts = np.bincount(idx, minlength=K).reshape(K_ctx, A).astype(np.float64)
        totals = counts.sum(axis=1, keepdims=True)
        D = 0.75
        disc = np.maximum(counts - D, 0.0)
        n_pos = (counts > 0).sum(axis=1, keepdims=True).astype(np.float64)
        backoff = p_prev[None, :] if o == 2 else p_prev[np.arange(K_ctx) % (A ** (o - 2)), :]
        p_prev = np.where(totals > 0, (disc + D * n_pos * backoff) / np.maximum(totals, 1.0), backoff)
    lp4 = np.log(np.maximum(p_prev, 1e-12)).ravel()

    def score(s):
        xs = [ord(c) - 97 if "a" <= c <= "z" else -1 for c in s]
        tot, cnt = 0.0, 0
        for i in range(len(xs) - 3):
            a, b, c, d = xs[i], xs[i + 1], xs[i + 2], xs[i + 3]
            if a >= 0 and b >= 0 and c >= 0 and d >= 0:
                tot += float(lp4[((a * 26 + b) * 26 + c) * 26 + d])
                cnt += 1
        return tot / cnt, cnt

    real_sc, nwin = score(decrypt(ct, order))
    rng = random.Random(11184)
    nulls = []
    perm = list(order)
    for _ in range(2000):
        rng.shuffle(perm)
        nulls.append(score(decrypt(ct, perm))[0])
    mu, sd, mx = statistics.mean(nulls), statistics.stdev(nulls), max(nulls)
    z = (real_sc - mu) / sd
    exc = sum(1 for x in nulls if x >= real_sc)
    print(f"Ctrl 1 (2,000 random orders, frozen 40% Wiki 4-gram): real={real_sc:.6f} ({nwin} win) vs {mu:.6f} +/- {sd:.6f} (max={mx:.6f}), z={z:.2f}, exc={exc}/2000")
    assert exc == 0 and z > 10.0


def run_bigram_ctrl1(ct, order):
    common_ru_bg = {
        "st", "no", "en", "to", "na", "ov", "ni", "ra", "ko", "po", "pr", "ro", "al", "ne", "or",
        "os", "re", "an", "te", "er", "in", "ol", "go", "ta", "li", "at", "le", "es", "on", "el",
        "sk", "ka", "vo", "et", "ia", "ri", "ny", "se", "ch", "od", "la", "tr", "em", "va", "de",
        "me", "ot", "it", "ti", "om", "lo", "ie", "sp", "sh", "ve", "do", "za", "so", "ob", "mi",
    }
    def bg_share(s):
        tot = hit = 0
        for i in range(len(s) - 1):
            a, b = s[i], s[i + 1]
            if "a" <= a <= "z" and "a" <= b <= "z":
                tot += 1
                if a + b in common_ru_bg:
                    hit += 1
        return hit / tot

    real_sc = bg_share(decrypt(ct, order))
    rng = random.Random(11184)
    nulls = []
    perm = list(order)
    for _ in range(2000):
        rng.shuffle(perm)
        nulls.append(bg_share(decrypt(ct, perm)))
    mu, sd, mx = statistics.mean(nulls), statistics.stdev(nulls), max(nulls)
    z = (real_sc - mu) / sd
    exc = sum(1 for x in nulls if x >= real_sc)
    print(f"Ctrl 1 (2,000 random orders, common Russian bigram share): real={real_sc:.5f} vs {mu:.5f} +/- {sd:.5f} (max={mx:.5f}), z={z:.2f}, exc={exc}/2000")
    assert exc == 0 and z > 6.0


def main():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    ct = "".join(t for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines()
                 for t in ln.partition("#")[0].split())
    order = key["order"]
    gz = find_wiki_corpus()
    if gz is not None:
        run_wiki_4gram_ctrl1(ct, order, gz)
    else:
        run_bigram_ctrl1(ct, order)
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    refit = prof["outcome"]["validation"]["nulls"]["refit"]
    print(f"Ctrl 2 (recorded 25-shuffle fresh SA+Or-opt refits, held-out 4-gram): n={refit['n']}, z={refit['z']:.2f}, p={refit['p']:.6f}")
    assert refit["p"] == 0.0 and refit["z"] > 10.0


if __name__ == "__main__":
    main()
