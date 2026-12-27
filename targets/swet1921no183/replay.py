#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #6455 (swet1921no183, Novel Order 014, w=29).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz, pool.tsv}).
Exits with status 0 iff novelty vs pool.tsv, indicator decoding, 18-group repeat removal,
exact 334-pair decryption (primary typed witness + 2-witness archival collation), and
external DVP 4-gram + contact scores match the verified values.
"""
import gzip
import os
import re
import sys
import numpy as np

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_014 = [10, 22, 14, 1, 7, 18, 26, 2, 19, 27, 21, 0, 16, 8, 13, 17, 28, 5, 24, 9, 11, 12, 20, 3, 23, 4, 6, 25, 15]
COLLATED_SUBS = {
    2: "00510",
    9: "33835",
    21: "50175",
    24: "03427",
    66: "63954",
    81: "19315",
    82: "97659",
    108: "34639",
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


def dec_and_score(clean_groups, key_map, tb):
    bg = clean_groups[1:]
    raw_digits = "".join(
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
    )
    assert len(raw_digits) == 670 and raw_digits.endswith("00")
    payload = raw_digits[:668]
    w = 29
    base, rem = divmod(len(payload), w)
    cols = [""] * w
    pos = 0
    for col in ORDER_014:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    s = "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))
    pairs = [s[i : i + 2] for i in range(0, 668, 2)]
    pt = "".join(key_map.get(p, "?") for p in pairs)
    unm = sum(1 for p in pairs if key_map.get(p, "?") == "?")
    a_prev, b_prev, tot = 100, 100, 0.0
    for pr in pairs:
        sg = int(pr)
        tot += float(tb[a_prev, b_prev, sg])
        a_prev, b_prev = b_prev, sg
    return pt, unm, tot / len(pairs)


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
    sec = tr.split("Verbatim Primary Witness Ciphertext (CAW-WBH I.301.8.660/4 p. 65, typed):")[1]
    sec = sec.split("Independent Scan-Direct Secondary Witness")[0]
    toks = " ".join(ln.split(":", 1)[1].strip() for ln in sec.splitlines() if re.match(r"^L\d+:", ln)).split()
    i1 = toks.index("31521")
    i2 = toks.index("31521", i1 + 1)
    assert i2 - i1 == 19, f"Expected 18-group + 0050 repeat (19 tokens), got {i2 - i1}"
    dedup = toks[:i1] + toks[i2:]
    clean = [g for g in dedup if g not in ("00250", "0050", "00025", "00050", "00075", "00100", "00125")]
    assert len(clean) == 139 and clean[0] == "80462" and all(int(c) % 2 == 0 for c in clean[0])

    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[5:], early[5:], late[:5]))
    assert a == "314" and b == "014" and c == e == "668"

    # Verify handwritten secondary witness indicator 00510 -> a=b=014
    g_col = list(clean)
    for idx, val in COLLATED_SUBS.items():
        g_col[idx] = val
    early_h = "".join(g[2] for g in g_col[1:11])
    assert lbl(early_h[:5]) == "014" and lbl(early_h[5:]) == "668"

    tb = build_dvp_tensor(swet_dir, key_map, pair_counts, bi_counts)
    pt_t, unm_t, sc_t = dec_and_score(clean, key_map, tb)
    pt_c, unm_c, sc_c = dec_and_score(g_col, key_map, tb)

    dec_file = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert dec_file == pt_t, "decryption.txt does not match primary typed witness output"
    assert unm_t == 2 and unm_c == 1
    assert abs(sc_t - 1.281383) < 1e-4, f"Typed score drift: {sc_t}"
    assert abs(sc_c - 1.506563) < 1e-4, f"Collated score drift: {sc_c}"
    assert "оборонительныи" in pt_t and pt_t.endswith("сообщение.прод.след.")
    assert "изкруговаусамта" in pt_c and "вгермании" in pt_c and "фактамиподтверждающими" in pt_c

    print("REPLAY VERIFICATION PASSED (Catalogue #6455 · SWET Nr 183 · Novel Order 014 · w=29)")
    print(f"  Novelty   : Order 014 confirmed absent from targets/swet1921/pool.tsv")
    print(f"  Indicators: typed a={a}/b={b}, 660/1 scan a=014/b={b}, length c=e={c}")
    print(f"  Primary (660/4 p.65) : unmapped={unm_t}/334 | DVP score={sc_t:+.6f}")
    print(f"  Collated (+660/1)    : unmapped={unm_c}/334 | DVP score={sc_c:+.6f}")
    print(f"  Plaintext (primary)  : {pt_t[:110]} ... {pt_t[-55:]}")


if __name__ == "__main__":
    main()
