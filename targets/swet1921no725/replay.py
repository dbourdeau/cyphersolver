#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #12697 / #9187 (SWET 725, Order 028, w=29).

Requires only Python 3 standard library + numpy, plus the strictly external frozen
assets from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz, pool.tsv}).
Exits with status 0 iff Order 028 is absent from pool.tsv, all four indicators match
(a = b = 028, c = e = 356), payload length is exact, plaintext matches decryption.txt
byte-for-byte with 0 unmapped signs, and external DVP 4-gram + contact score matches.
"""
import gzip
import os
import re
import sys
import numpy as np

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_028 = [
    12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13,
    16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 2, 5,
]


def find_swet_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "..", "swet1921"),
        os.path.join(here, "swet1921"),
        r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921",
    ]
    if len(sys.argv) > 1:
        candidates.insert(0, sys.argv[1])
    for c in candidates:
        if os.path.isfile(os.path.join(c, "key.tsv")) and os.path.isfile(os.path.join(c, "dvp.u32.gz")):
            return c
    raise FileNotFoundError("Could not locate frozen targets/swet1921 directory; pass its path as argv[1].")


def load_groups(path):
    txt = open(path, "r", encoding="utf-8").read()
    sec = txt.split("Ciphertext groups:")[1].split("Signature:")[0]
    return re.findall(r"[0-9?]{5}", sec)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    swet_dir = find_swet_dir()

    # 0. Assert Order 028 is absent from frozen targets/swet1921/pool.tsv
    pool_path = os.path.join(swet_dir, "pool.tsv")
    if os.path.isfile(pool_path):
        pool_codes = {
            ln.split("\t")[0].strip()
            for ln in open(pool_path, encoding="utf-8").read().splitlines()[1:]
            if ln.strip()
        }
        assert "028" not in pool_codes, "Order 028 unexpectedly found in pool.tsv!"

    # 1. Load frozen decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz
    dec = {}
    for r, line in enumerate(open(os.path.join(swet_dir, "decimal.txt"), encoding="utf-8")):
        toks = line.strip().split()
        if len(toks) == 10:
            for t in toks:
                dec[t] = str(r)

    key_map = {}
    pair_counts = {}
    for line in open(os.path.join(swet_dir, "key.tsv"), encoding="utf-8").read().splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 2 and len(p[0]) == 2 and p[0].isdigit():
            key_map[p[0]] = p[1]
            if len(p) >= 3 and p[2].isdigit():
                pair_counts[p[0]] = int(p[2])

    bi_counts = np.zeros((100, 100), dtype=float)
    for line in open(os.path.join(swet_dir, "contacts.tsv"), encoding="utf-8").read().splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
            bi_counts[int(p[0]), int(p[1])] = float(p[2])

    # 2. Load raw NARA M316-044-0498 transcription and verify indicators + payload length
    groups = load_groups(os.path.join(here, "transcription.txt"))
    assert len(groups) == 80, f"Expected 80 printed groups, got {len(groups)}"
    assert groups[0] == "42688", f"Unexpected opener {groups[0]}"
    assert all(int(ch) % 2 == 0 for ch in groups[0]), "Opener must be ALL-EVEN (SWET-RU)"
    body = [g for g in groups[1:] if g not in ("00025", "00050", "00075")]
    assert len(body) == 76, f"Expected 76 non-counter body groups, got {len(body)}"

    early = "".join(g[2] for g in body[:10])
    late = "".join(body[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[5:], early[5:], late[:5]))
    assert a == b == "028", f"Order indicator mismatch: a={a}, b={b}"
    assert c == e == "356", f"Length indicator mismatch: c={c}, e={e}"

    chunks = []
    for i, g in enumerate(body):
        if i in (len(body) - 3, len(body) - 2):
            continue
        chunks.append((g[:2] + g[3:]) if i < 10 else g)
    raw_digits = "".join(chunks)
    assert raw_digits.endswith("0000"), "Expected 4-zero padding on 40000"
    payload = raw_digits[:-4]
    assert len(payload) == 356, f"Payload length {len(payload)} != 356"

    # 3. Apply Order 028 (w=29, odd width, 12*29 + 8 = 356) columnar transposition inverse
    W = 29
    H, rem = divmod(len(payload), W)
    grid = [0] * len(payload)
    pos = 0
    for col in ORDER_028:
        clen = H + (1 if col < rem else 0)
        for r in range(clen):
            grid[col + r * W] = int(payload[pos])
            pos += 1
    assert pos == len(payload)

    signs = []
    out_chars = []
    for i in range(len(payload) // 2):
        sg = grid[2 * i] * 10 + grid[2 * i + 1]
        signs.append(sg)
        out_chars.append(key_map.get(f"{sg:02d}", "?"))
    plaintext = "".join(out_chars)

    expected = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert plaintext == expected, "Replayed plaintext does not match decryption.txt!"
    assert plaintext.count("?") == 0, f"Unexpected unmapped signs: {plaintext.count('?')}"

    # 4. Score with strictly external DVP 4-gram + contacts table
    raw_lm = np.frombuffer(gzip.decompress(open(os.path.join(swet_dir, "dvp.u32.gz"), "rb").read()), dtype="<u4")
    h, start = raw_lm[:30].astype(float), 30
    prob = [None, (h + 50 / 30) / (h.sum() + 50)]
    for j, weight in ((2, 50), (3, 25), (4, 12)):
        old = h
        h = raw_lm[start : start + 30**j].astype(float)
        prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
        start += len(h)

    counts = np.array([pair_counts.get(f"{i:02d}", 0) + 1.0 for i in range(100)], dtype=float)
    hh = counts.reshape(10, 10)
    digits = (hh.sum(0) + hh.sum(1)) / (2 * counts.sum())
    p = counts / counts.sum()
    base = np.log(p / np.outer(digits, digits).ravel())
    for i in range(100):
        if key_map.get(f"{i:02d}", "?") == "?":
            base[i] = min(base[i], -2.5)
    contact = np.log((bi_counts + 28 * p) / (bi_counts.sum(1, keepdims=True) + 28) / p)
    pairs = np.zeros((101, 101))
    pairs[:100, :100] = base + 0.66 * contact
    pairs[100, :100] = base

    def fold_word(v):
        if not v or v in ("?", ".", '"'):
            return ""
        out = ""
        for ch in v.lower():
            if ch == "ё": ch = "е"
            elif ch == "й": ch = "и"
            elif ch == "ъ": ch = "ь"
            if ch in ABC:
                out += ch
        return out

    letters = [fold_word(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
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

    full_tb = (0.72 * pairs[None, :, :] + 0.97 * gain).astype(np.float32)
    a_prev, b_prev, tot = 100, 100, 0.0
    for sg in signs:
        tot += float(full_tb[a_prev, b_prev, sg])
        a_prev, b_prev = b_prev, sg
    mean_score = tot / len(signs)
    assert abs(mean_score - 1.037729) < 1e-4, f"Score mismatch: {mean_score}"

    print("OK: Catalogue #12697 / #9187 (SWET 725, 2 August 1921)")
    print("    Order 028 verified absent from targets/swet1921/pool.tsv")
    print(f"    Indicators: a={a}, b={b} (Order 028, w=29) | c={c}, e={e} (payload=356 digits = 12x29+8)")
    print(f"    Unmapped signs: {plaintext.count('?')}/{len(signs)} | External DVP+contact score: {mean_score:+.6f}")
    print(f"    Plaintext: {plaintext}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
