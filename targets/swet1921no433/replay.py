#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #12687 (SWET 433, Novel Order 046, w=26).

Requires only Python 3 standard library + numpy, plus the strictly external frozen
assets from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}).
Exits with status 0 iff all indicator checks, length checks, exact 442-pair plaintext
replay, and external DVP 4-gram + contact score match the verified values.
"""
import gzip
import json
import os
import re
import sys
import numpy as np

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_046 = [18, 25, 3, 2, 15, 12, 19, 24, 8, 6, 9, 14, 16, 21, 23, 5, 13, 20, 1, 17, 22, 0, 10, 11, 7, 4]

def find_swet_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    cands = [
        os.path.join(here, "..", "swet1921"),
        os.path.join(here, "swet1921"),
        r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921",
    ]
    if len(sys.argv) > 1:
        cands.insert(0, sys.argv[1])
    for c in cands:
        if os.path.isfile(os.path.join(c, "key.tsv")) and os.path.isfile(os.path.join(c, "dvp.u32.gz")):
            return c
    raise FileNotFoundError("Could not locate frozen targets/swet1921 directory; pass its path as argv[1].")

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    swet_dir = find_swet_dir()

    dec = {t: str(r) for r, ln in enumerate(open(os.path.join(swet_dir, "decimal.txt"), encoding="utf-8")) for t in ln.strip().split()}
    key_map, pair_counts = {}, {}
    for line in open(os.path.join(swet_dir, "key.tsv"), encoding="utf-8").read().splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 2 and len(p[0]) == 2 and p[0].isdigit():
            key_map[p[0]] = p[1]
            if len(p) >= 3 and p[2].isdigit(): pair_counts[p[0]] = int(p[2])
    bi_counts = np.zeros((100, 100), dtype=float)
    for line in open(os.path.join(swet_dir, "contacts.tsv"), encoding="utf-8").read().splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
            bi_counts[int(p[0]), int(p[1])] = float(p[2])
    if sum(pair_counts.values()) == 0:
        row_s = bi_counts.sum(1)
        for i in range(100): pair_counts[f"{i:02d}"] = int(row_s[i])

    tr = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    sec = tr.split("Verbatim Ciphertext (from WWI Cipher Repository witness):")[1]
    sec = re.sub(r"[\[\]]", "", sec)
    grps = [t[:5] for t in sec.split() if re.fullmatch(r"[0-9]{5,6}", t)]
    clean = [g for g in grps if not (g.startswith("00") and int(g) in range(25, 500, 25))]
    assert clean[0] == "40086" and all(int(c) % 2 == 0 for c in clean[0])
    body = clean[1:]
    early = "".join(g[2] for g in body[:10])
    late = "".join(body[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[5:], early[5:], late[:5]))
    assert a == b == "046", f"Order mismatch: a={a}, b={b}"
    assert c == e == "884", f"Length mismatch: c={c}, e={e}"

    chunks = [(g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(body) if i not in (len(body)-3, len(body)-2)]
    raw_digits = "".join(chunks)
    assert len(raw_digits) == 885 and raw_digits.endswith("0")
    payload = raw_digits[:884]

    # Decrypt columnar transposition (w=26, 26 x 34 = 884 exact)
    w = 26; H = 34
    grid = [""] * 884
    pos = 0
    for b_idx in range(w):
        col = ORDER_046[b_idx]
        for r in range(H):
            grid[col + r * w] = payload[pos]; pos += 1
    plain_digits = "".join(grid)
    pairs = [plain_digits[i:i+2] for i in range(0, 884, 2)]
    pt = "".join(key_map.get(p, "?") for p in pairs)
    unm = sum(1 for p in pairs if key_map.get(p, "?") == "?")
    assert unm == 0, f"Unexpected unmapped pairs: {unm}"
    assert pt.startswith("вашасемьиядинчетырелетнееобмундирование")
    assert pt.endswith("номеродинодинпятьа.стомоняков")

    # External DVP 4-gram + contact score
    raw_lm = np.frombuffer(gzip.decompress(open(os.path.join(swet_dir, "dvp.u32.gz"), "rb").read()), dtype="<u4")
    h, start = raw_lm[:30].astype(float), 30
    prob = [None, (h + 50 / 30) / (h.sum() + 50)]
    for j, weight in ((2, 50), (3, 25), (4, 12)):
        old = h; h = raw_lm[start : start + 30**j].astype(float)
        prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
        start += len(h)
    counts = np.array([pair_counts.get(f"{i:02d}", 0) + 1.0 for i in range(100)], dtype=float)
    hh = counts.reshape(10, 10)
    digits = (hh.sum(0) + hh.sum(1)) / (2 * counts.sum())
    p = counts / counts.sum()
    base = np.log(p / np.outer(digits, digits).ravel())
    for i in range(100):
        if key_map.get(f"{i:02d}", "?") == "?": base[i] = min(base[i], -2.5)
    contact = np.log((bi_counts + 28 * p) / (bi_counts.sum(1, keepdims=True) + 28) / p)
    pair_tb = np.zeros((101, 101)); pair_tb[:100, :100] = base + 0.66 * contact; pair_tb[100, :100] = base
    def fold(v):
        if not v or v in ("?", ".", '"'): return ""
        return "".join({"ё":"е","й":"и","ъ":"ь"}.get(ch, ch) for ch in v.lower() if {"ё":"е","й":"и","ъ":"ь"}.get(ch, ch) in ABC)
    letters = [fold(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array([sum(ABC.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts], dtype=np.int64)
    sizes = np.array(list(map(len, contexts)), dtype=np.int64)
    gain = np.zeros((101, 101, 101), dtype=float)
    for i, text in enumerate(letters[:100]):
        a2, size, value = prefixes.copy(), sizes.copy(), np.zeros(len(contexts))
        for ch in text:
            a2 = a2 * 30 + ABC.index(ch)
            for j in range(4):
                mask = size == j
                value[mask] += np.log(prob[j + 1][a2[mask]])
            a2, size = a2 % 27000, np.minimum(size + 1, 3)
        gain[:, :, i] = np.clip(value - value[-1], -4.0, 3.5).reshape(101, 101)
    tb = (0.72 * pair_tb[None, :, :] + 0.97 * gain).astype(np.float32)
    a_prev, b_prev, tot = 100, 100, 0.0
    for pr in pairs:
        sg = int(pr); tot += float(tb[a_prev, b_prev, sg]); a_prev, b_prev = b_prev, sg
    sc = tot / len(pairs)
    assert abs(sc - 0.690773) < 1e-4, f"Score drift: {sc}"

    print("REPLAY VERIFICATION PASSED (Catalogue #12687 · SWET 433 · Novel Order 046 · w=26)")
    print(f"  Indicators: a=b={a}, c=e={c} | Unmapped: {unm}/442 | Score: {sc:+.6f}")
    print(f"  Plaintext:  {pt[:110]} ... {pt[-50:]}")

if __name__ == "__main__":
    main()
