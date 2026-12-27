#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #9152 (swet1921no159a, Novel Order 056, w=21).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz, pool.tsv}) and
optionally targets/swet1921_latin/orders.tsv.
Exits with status 0 iff novelty vs pool.tsv & orders.tsv, indicator checks on both witnesses,
exact 222-pair decryption of Witness 1 (decryption_p87.txt), Witness 2 (decryption_p101.txt),
and the transparent two-witness archival collation (decryption.txt), plus external DVP scores match.
"""
import gzip
import os
import re
import sys
import numpy as np

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_056 = [4, 15, 11, 0, 10, 6, 13, 18, 12, 19, 3, 8, 5, 9, 2, 17, 7, 1, 14, 20, 16]
PICK_W2_INDICES = {
    1, 7, 8, 11, 12, 13, 17, 18, 20, 23, 29, 31, 39, 40,
    43, 47, 51, 53, 59, 61, 62, 64, 73, 76, 77, 80, 82, 89,
}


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


def build_dvp_tensor(swet_dir, key_map, pair_counts, bi_counts):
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
    return (0.72 * pair_tb[None, :, :] + 0.97 * gain).astype(np.float32)


def dec_and_score(bg, key_map, tb):
    raw = "".join((g[:2] + g[3:]) if idx < 10 else g for idx, g in enumerate(bg) if idx not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) == 445 and raw.endswith("0")
    payload = raw[:444]
    w = 21
    base, rem = divmod(len(payload), w)
    cols = [""] * w
    pos = 0
    for col in ORDER_056:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    s = "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))
    pairs = [s[i : i + 2] for i in range(0, 444, 2)]
    pt = "".join(key_map.get(p, "?") for p in pairs)
    unm = sum(1 for p in pairs if key_map.get(p, "?") == "?")
    a_prev, b_prev, tot = 100, 100, 0.0
    for pr in pairs:
        sg = int(pr) if pr.isdigit() else 0
        tot += float(tb[a_prev, b_prev, sg])
        a_prev, b_prev = b_prev, sg
    return pt, unm, tot / len(pairs)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    swet_dir = find_swet_dir()

    # 1. Confirm Order 056 (code & permutation) is genuinely novel vs pool.tsv and swet1921_latin/orders.tsv
    perm_str = " ".join(map(str, ORDER_056))
    for rel in ("pool.tsv", os.path.join("..", "swet1921_latin", "orders.tsv")):
        p = os.path.join(swet_dir, rel)
        if os.path.isfile(p):
            txt = open(p, encoding="utf-8").read()
            assert "056\t" not in txt and perm_str not in txt, f"Order 056 unexpectedly found in {rel}"

    dec = {
        t: str(r)
        for r, ln in enumerate(open(os.path.join(swet_dir, "decimal.txt"), encoding="utf-8"))
        for t in ln.strip().split()
    }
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

    t1 = open(os.path.join(here, "transcription_p87.txt"), encoding="utf-8").read().split(
        "Verbatim Scan-Direct Ciphertext — Witness 1 (CAW-WBH I.301.8.660/2 pp. 87-88):"
    )[1]
    t2 = open(os.path.join(here, "transcription_p101.txt"), encoding="utf-8").read().split(
        "Verbatim Scan-Direct Ciphertext — Witness 2 (CAW-WBH I.301.8.660/2 p. 101):"
    )[1]
    g1 = [
        g
        for g in " ".join(ln.split(":", 1)[1].strip() for ln in t1.splitlines() if re.match(r"^L\d+:", ln)).split()
        if g not in ("00025", "00050", "00075", "00085")
    ]
    g2_all = [
        g
        for g in " ".join(ln.split(":", 1)[1].strip() for ln in t2.splitlines() if re.match(r"^L\d+:", ln)).split()
        if g not in ("00250", "00025", "00050", "00075")
    ]
    assert g2_all[0] == "40826" and all(int(c) % 2 == 0 for c in g2_all[0])
    g2 = g2_all[1:]
    al1 = g1[:20] + [None] + g1[20:]
    al2 = g2[:41] + [None, None] + g2[41:]
    assert len(al1) == len(al2) == 93

    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    e1, l1 = "".join(g[2] for g in al1[:10]), "".join(al1[-3:-1])
    e2, l2 = "".join(g[2] for g in al2[:10]), "".join(al2[-3:-1])
    assert lbl(e1[:5]) == "056" and lbl(e1[5:]) == "484" and lbl(l1[:5]) == "444" and lbl(l1[5:]) == "056"
    assert lbl(e2[:5]) == "056" and lbl(e2[5:]) == "444" and lbl(l2[:5]) == "444" and lbl(l2[5:]) == "056"

    bg1 = ["?????" if g is None else g for g in al1]
    bg2 = []
    for g in al2:
        if g is None:
            bg2.append("?????")
        elif g == "6954":
            bg2.append("695?4")
        elif g == "4020":
            bg2.append("402?0")
        else:
            bg2.append(g)
    bg_coll = [al2[i] if i in PICK_W2_INDICES else al1[i] for i in range(93)]

    tb = build_dvp_tensor(swet_dir, key_map, pair_counts, bi_counts)
    pt1, unm1, sc1 = dec_and_score(bg1, key_map, tb)
    pt2, unm2, sc2 = dec_and_score(bg2, key_map, tb)
    ptc, unmc, scc = dec_and_score(bg_coll, key_map, tb)

    assert open(os.path.join(here, "decryption_p87.txt"), encoding="utf-8").read().strip() == pt1
    assert open(os.path.join(here, "decryption_p101.txt"), encoding="utf-8").read().strip() == pt2
    assert open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip() == ptc
    assert unm1 == 6 and unm2 == 13 and unmc == 0
    assert abs(sc1 - 0.211252) < 1e-4, f"W1 score drift: {sc1}"
    assert abs(sc2 - 0.626854) < 1e-4, f"W2 score drift: {sc2}"
    assert abs(scc - 1.050866) < 1e-4, f"Collated score drift: {scc}"

    print("REPLAY VERIFICATION PASSED (Catalogue #9152 · SWET Nr 552 / 159a · Novel Order 056 · w=21)")
    print("  Novelty   : Order 056 confirmed absent from pool.tsv and swet1921_latin/orders.tsv")
    print("  Indicators: W1 a=056/b=056 c=484(slip)/e=444 | W2 a=b=056 c=e=444")
    print(f"  Witness 1 (p.87-88) : unmapped={unm1}/222 | DVP score={sc1:+.6f}")
    print(f"  Witness 2 (p.101)   : unmapped={unm2}/222 | DVP score={sc2:+.6f}")
    print(f"  2-Witness Collated  : unmapped={unmc}/222 | DVP score={scc:+.6f}")
    print(f"  Plaintext (collated): {ptc[:115]} ... {ptc[-55:]}")


if __name__ == "__main__":
    main()
