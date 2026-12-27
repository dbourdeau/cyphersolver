#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #6487 (swet1921latin_no195, Order 061, w=21).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
from cyphersolver_repo:
  - targets/swet1921/{decimal.txt, pool.tsv}
  - targets/swet1921_latin/{key.tsv, extended_key.tsv, orders.tsv}
  - lang/cache/en-modern.o4.ns.npy

Exits with status 0 iff Order 061 is absent from pool.tsv and orders.tsv, all four indicators
match (a = b = 061, c = e = 152), opener 17359 is all-odd (SWET-Latin), payload is 152 digits,
frozen 80-cell output matches decryption.txt byte-for-byte, extended_key.tsv confirms 98=y (x3)
and 30=im (x2), and external English 4-gram scores match the verified values.
"""
import os
import re
import sys
import numpy as np

ORDER_061 = [1, 16, 15, 18, 9, 14, 5, 2, 0, 7, 12, 8, 13, 3, 6, 20, 17, 10, 19, 11, 4]


def find_repo_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    cands = [
        os.path.join(here, "..", ".."),
        r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo",
    ]
    if len(sys.argv) > 1:
        cands.insert(0, sys.argv[1])
    for c in cands:
        if (
            os.path.isfile(os.path.join(c, "lang", "cache", "en-modern.o4.ns.npy"))
            and os.path.isfile(os.path.join(c, "targets", "swet1921_latin", "key.tsv"))
            and os.path.isfile(os.path.join(c, "targets", "swet1921", "decimal.txt"))
        ):
            return c
    raise FileNotFoundError(
        "Could not locate cyphersolver_repo (need lang/cache/en-modern.o4.ns.npy and targets/swet1921_latin/key.tsv); pass its path as argv[1]."
    )


def load_key_tsv(path):
    tbl = {}
    for ln in open(path, encoding="utf-8").read().splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 2 and len(p[0].strip()) == 2 and p[0].strip().isdigit():
            tbl[p[0].strip()] = p[1].strip()
    return tbl


def score_en_4gram(pairs, tbl, lp):
    tot = 0.0
    n_win = 0
    buf = []
    for pr in pairs:
        v = tbl.get(pr, "?")
        if v.isalpha():
            for ch in v.lower():
                buf.append(ord(ch) - 97)
                if len(buf) >= 4:
                    c0, c1, c2, c3 = buf[-4], buf[-3], buf[-2], buf[-1]
                    tot += float(lp[((c0 * 26 + c1) * 26 + c2) * 26 + c3])
                    n_win += 1
        else:
            buf.clear()
    return n_win, tot / max(1, n_win)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    repo = find_repo_dir()
    swet_dir = os.path.join(repo, "targets", "swet1921")
    lat_dir = os.path.join(repo, "targets", "swet1921_latin")

    # 0. Assert Order 061 is absent from frozen pool.tsv and orders.tsv
    pool_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(swet_dir, "pool.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    assert "061" not in pool_codes, "Order 061 unexpectedly present in pool.tsv!"
    lat_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(lat_dir, "orders.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    assert "061" not in lat_codes, "Order 061 unexpectedly present in swet1921_latin/orders.tsv!"

    # 1. Load frozen decimal.txt and SWET-Latin tables
    dec = {
        t: str(r)
        for r, ln in enumerate(open(os.path.join(swet_dir, "decimal.txt"), encoding="utf-8"))
        for t in ln.strip().split()
    }
    tbl80 = load_key_tsv(os.path.join(lat_dir, "key.tsv"))
    tbl90 = load_key_tsv(os.path.join(lat_dir, "extended_key.tsv"))

    # 2. Load verbatim transcription and verify opener + four-way indicators + payload length
    tr = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    sec = tr.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{5}", sec)
    assert len(groups) == 37, f"Expected 37 groups, got {len(groups)}"
    assert groups[0] == "17359", f"Unexpected opener {groups[0]}"
    assert all(int(ch) % 2 == 1 for ch in groups[0]), "Opener 17359 must be ALL-ODD (SWET-Latin)"
    body = [g for g in groups[1:] if g != "00025"]
    assert len(body) == 35, f"Expected 35 non-counter body groups, got {len(body)}"

    early = "".join(g[2] for g in body[:10])
    late = "".join(body[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[5:], early[5:], late[:5]))
    assert a == b == "061", f"Order indicator mismatch: a={a}, b={b}"
    assert c == e == "152", f"Length indicator mismatch: c={c}, e={e}"

    chunks = [
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(body)
        if i not in (len(body) - 3, len(body) - 2)
    ]
    raw_digits = "".join(chunks)
    assert len(raw_digits) == 155 and raw_digits.endswith("000"), f"Unexpected raw tail: {raw_digits[-5:]}"
    payload = raw_digits[:-3]
    assert len(payload) == 152, f"Payload length {len(payload)} != 152"

    # 3. Apply Order 061 (w=21, odd width, 7*21 + 5 = 152) columnar transposition inverse
    W = 21
    H, rem = divmod(len(payload), W)
    grid = [""] * len(payload)
    pos = 0
    for col in ORDER_061:
        clen = H + (1 if col < rem else 0)
        for r in range(clen):
            grid[col + r * W] = payload[pos]
            pos += 1
    assert pos == len(payload)
    plain_digits = "".join(grid)
    pairs = [plain_digits[i : i + 2] for i in range(0, len(plain_digits), 2)]
    assert len(pairs) == 76

    # Confirm extended_key.tsv cell attestations (98=y x3, 30=im x2)
    assert pairs[29] == "98" and pairs[37] == "98" and pairs[68] == "98"
    assert pairs[56] == "30" and pairs[62] == "30"

    pt80 = "".join(tbl80.get(p, "?") for p in pairs)
    pt90 = "".join(tbl90.get(p, "?") for p in pairs)

    expected = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert pt80 == expected, "Frozen 80-cell output does not match decryption.txt!"
    assert pt80.count("?") == 6, f"Expected 6 unmapped pairs (80-cell), got {pt80.count('?')}"
    assert pt90.count("?") == 1, f"Expected 1 unmapped pair (90-cell), got {pt90.count('?')}"
    assert "chattopadhya" in pt90 and "immediately" in pt90

    # 4. External English 4-gram scoring
    lp = np.load(os.path.join(repo, "lang", "cache", "en-modern.o4.ns.npy")).astype(np.float64)
    w80, sc80 = score_en_4gram(pairs, tbl80, lp)
    w90, sc90 = score_en_4gram(pairs, tbl90, lp)
    assert abs(sc80 - (-3.068075)) < 1e-4, f"80-cell score drift: {sc80}"
    assert abs(sc90 - (-3.140743)) < 1e-4, f"90-cell score drift: {sc90}"

    print("OK: Catalogue #6487 (SWET-Latin Nr. 195, 11 May 1921, English)")
    print("    Order 061 verified absent from targets/swet1921/pool.tsv and targets/swet1921_latin/orders.tsv")
    print(f"    Indicators: a={a}, b={b} (Order 061, w=21) | c={c}, e={e} (payload=152 digits = 7x21+5)")
    print(f"    Frozen 80-cell   : unmapped=6/76 | windows={w80} | en-modern.o4.ns={sc80:+.6f}")
    print(f"    Extended 90-cell : unmapped=1/76 | windows={w90} | en-modern.o4.ns={sc90:+.6f}")
    print(f"    Plaintext (80c)  : {pt80}")
    print(f"    Plaintext (90c)  : {pt90}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
