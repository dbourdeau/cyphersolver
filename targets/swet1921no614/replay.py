#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #9176 (swet1921no614, Order 014, w=29).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz, pool.tsv}).
Exits with status 0 iff novelty vs pool.tsv, indicator decoding (a=b=014, c=e=622),
exact 311-pair scan-direct decryption (decryption.txt), and external DVP 4-gram + contact
score match the verified values.
"""
import gzip
import os
import re
import sys
import numpy as np

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_014 = [10, 22, 14, 1, 7, 18, 26, 2, 19, 27, 21, 0, 16, 8, 13, 17, 28, 5, 24, 9, 11, 12, 20, 3, 23, 4, 6, 25, 15]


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
    raise FileNotFoundError(
        "Could not locate frozen targets/swet1921 directory; pass its path as argv[1]."
    )


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    swet_dir = find_swet_dir()

    dec = {
        t: str(r)
        for r, ln in enumerate(open(os.path.join(swet_dir, "decimal.txt"), encoding="utf-8"))
        for t in ln.strip().split()
    }
    pool_path = os.path.join(swet_dir, "pool.tsv")
    if os.path.isfile(pool_path):
        existing_codes = {
            ln.split("\t")[0].strip()
            for ln in open(pool_path, encoding="utf-8").read().splitlines()[1:]
            if ln.strip()
        }
        assert "014" not in existing_codes, "Order 014 unexpectedly found in pool.tsv"

    key_map, pair_counts = {}, {}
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
    if sum(pair_counts.values()) == 0:
        row_s = bi_counts.sum(1)
        for i in range(100):
            pair_counts[f"{i:02d}"] = int(row_s[i])

    tr = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    sec = tr.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/2 pp. 120-121):")[1]
    toks = " ".join(ln.split(":", 1)[1].strip() for ln in sec.splitlines() if re.match(r"^P\d+_L\d+:", ln)).split()
    clean = [g for g in toks if g not in ("00025", ".0050", "00050", "00075", "00100", "00125")]
    assert len(clean) == 130 and clean[0] == "2648:"
    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[5:], early[5:], late[:5]))
    assert a == b == "014", f"Order mismatch: a={a}, b={b}"
    assert c == e == "622", f"Length mismatch: c={c}, e={e}"

    raw_digits = "".join(
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
    )
    assert len(raw_digits) == 625 and raw_digits.endswith("000")
    payload = raw_digits[:622]

    w = 29
    base, rem = divmod(len(payload), w)
    cols = [""] * w
    pos = 0
    for col in ORDER_014:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    s = "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))
    pairs = [s[i : i + 2] for i in range(0, 622, 2)]
    pt = "".join(key_map.get(p, "?") for p in pairs)
    unm = sum(1 for p in pairs if key_map.get(p, "?") == "?")
    assert unm == 1, f"Expected exactly 1 unmapped pair (9? from ?9719), got {unm}"

    dec_file = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert dec_file == pt, "decryption.txt does not match exact scan-direct key output"
    assert '"трансбалт"можетбыть' in pt and 'от"зарха".прошупринятьмеры' in pt

    # External DVP 4-gram + contact score (with ?9719 pair 9? scored as unmapped 00)
    raw_lm = np.frombuffer(
        gzip.decompress(open(os.path.join(swet_dir, "dvp.u32.gz"), "rb").read()), dtype="<u4"
    )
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
    base_s = np.log(p / np.outer(digits, digits).ravel())
    for i in range(100):
        if key_map.get(f"{i:02d}", "?") == "?":
            base_s[i] = min(base_s[i], -2.5)
    contact = np.log((bi_counts + 28 * p) / (bi_counts.sum(1, keepdims=True) + 28) / p)
    pair_tb = np.zeros((101, 101))
    pair_tb[:100, :100] = base_s + 0.66 * contact
    pair_tb[100, :100] = base_s

    def fold(v):
        if not v or v in ("?", ".", '"'):
            return ""
        return "".join(
            {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch)
            for ch in v.lower()
            if {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch) in ABC
        )

    letters = [fold(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array(
        [sum(ABC.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts],
        dtype=np.int64,
    )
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
        sg = int(pr) if pr.isdigit() else 0
        tot += float(tb[a_prev, b_prev, sg])
        a_prev, b_prev = b_prev, sg
    sc = tot / len(pairs)
    assert abs(sc - 0.921417) < 1e-4, f"Score drift: {sc}"

    print("REPLAY VERIFICATION PASSED (Catalogue #9176 · SWET Nr 614 · Blind Order 014 · w=29)")
    print(f"  Indicators: a=b={a}, c=e={c} | Unmapped: {unm}/311 | Score: {sc:+.6f}")
    print(f"  Plaintext : {pt[:115]} ... {pt[-55:]}")


if __name__ == "__main__":
    main()
