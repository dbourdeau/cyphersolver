#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #9082 (swet1921latin_no302, Order 056, w=21).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
from cyphersolver_repo:
  - targets/swet1921/{decimal.txt, pool.tsv}
  - targets/swet1921_latin/{key.tsv, extended_key.tsv, orders.tsv}
  - lang/cache/de-modern.o4.ns.npy

Exits with status 0 iff Order 056 is absent from pool.tsv and orders.tsv, all four indicators
match (a = b = 056, c = e = 314), opener 91537 is all-odd (SWET-Latin), payload is 314 digits,
frozen 80-cell output matches decryption.txt byte-for-byte, extended_key.tsv maps 156/157 pairs
confirming 27=ph, 91=pe, 98=y, 35=c, and external German 4-gram scores match verified values.
"""
import os
import re
import sys
import numpy as np

ORDER_056 = [4, 15, 11, 0, 10, 6, 13, 18, 12, 19, 3, 8, 5, 9, 2, 17, 7, 1, 14, 20, 16]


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
            os.path.isfile(os.path.join(c, "lang", "cache", "de-modern.o4.ns.npy"))
            and os.path.isfile(os.path.join(c, "targets", "swet1921_latin", "key.tsv"))
            and os.path.isfile(os.path.join(c, "targets", "swet1921", "decimal.txt"))
        ):
            return c
    raise FileNotFoundError(
        "Could not locate cyphersolver_repo (need lang/cache/de-modern.o4.ns.npy and targets/swet1921_latin/key.tsv); pass its path as argv[1]."
    )


def load_key_tsv(path):
    tbl = {}
    for ln in open(path, encoding="utf-8").read().splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 2 and len(p[0].strip()) == 2 and p[0].strip().isdigit():
            tbl[p[0].strip()] = p[1].strip()
    return tbl


def score_de_4gram(pairs, tbl, lp):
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

    # 0. Assert Order 056 is absent from frozen pool.tsv and orders.tsv
    pool_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(swet_dir, "pool.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    assert "056" not in pool_codes, "Order 056 unexpectedly present in pool.tsv!"
    lat_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(lat_dir, "orders.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    assert "056" not in lat_codes, "Order 056 unexpectedly present in swet1921_latin/orders.tsv!"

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
    groups = [
        g
        for ln in sec.splitlines()
        if not ln.strip().startswith("#")
        for g in re.findall(r"[0-9?]{5}", ln)
    ]
    assert len(groups) == 70, f"Expected 70 groups, got {len(groups)}"
    assert groups[0] == "91537", f"Unexpected opener {groups[0]}"
    assert all(int(ch) % 2 == 1 for ch in groups[0]), "Opener 91537 must be ALL-ODD (SWET-Latin)"
    body = [g for g in groups[1:] if g not in ("00025", "00050")]
    assert len(body) == 67, f"Expected 67 non-counter body groups, got {len(body)}"

    early = "".join(g[2] for g in body[:10])
    late = "".join(body[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[5:], early[5:], late[:5]))
    assert a == b == "056", f"Order indicator mismatch: a={a}, b={b}"
    assert c == e == "314", f"Length indicator mismatch: c={c}, e={e}"

    chunks = [
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(body)
        if i not in (len(body) - 3, len(body) - 2)
    ]
    raw_digits = "".join(chunks)
    assert len(raw_digits) == 315 and raw_digits.endswith("0"), f"Unexpected raw tail: {raw_digits[-5:]}"
    payload = raw_digits[:314]
    assert len(payload) == 314, f"Payload length {len(payload)} != 314"

    # 3. Apply Order 056 (w=21, odd width, 14*21 + 20 = 314) columnar transposition inverse
    W = 21
    H, rem = divmod(len(payload), W)
    grid = [""] * len(payload)
    pos = 0
    for col in ORDER_056:
        clen = H + (1 if col < rem else 0)
        for r in range(clen):
            grid[col + r * W] = payload[pos]
            pos += 1
    assert pos == len(payload)
    plain_digits = "".join(grid)
    pairs = [plain_digits[i : i + 2] for i in range(0, len(plain_digits), 2)]
    assert len(pairs) == 157

    # Confirm extended_key.tsv cell attestations (27=ph, 35=c, 91=pe, 98=y)
    assert pairs[28] == "27" and pairs[36] == "35" and pairs[42] == "91" and pairs[55] == "98"

    pt80 = "".join(tbl80.get(p, "?") for p in pairs)
    pt90 = "".join(tbl90.get(p, "?") for p in pairs)

    expected = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert pt80 == expected, "Frozen 80-cell output does not match decryption.txt!"
    assert pt80.count("?") == 7, f"Expected 7 unmapped pairs (80-cell), got {pt80.count('?')}"
    assert pt90.count("?") == 1, f"Expected 1 unmapped pair (90-cell), got {pt90.count('?')}"
    assert "leavenworth" in pt80 and "lochnerfederpressberlin" in pt80
    assert "billhaywood" in pt90 and "telegraphiert" in pt90 and "doppelpunkt" in pt90

    # 4. External German 4-gram scoring
    lp = np.load(os.path.join(repo, "lang", "cache", "de-modern.o4.ns.npy")).astype(np.float64)
    w80, sc80 = score_de_4gram(pairs, tbl80, lp)
    w90, sc90 = score_de_4gram(pairs, tbl90, lp)
    assert abs(sc80 - (-2.688485)) < 1e-4, f"80-cell score drift: {sc80}"
    assert abs(sc90 - (-2.951036)) < 1e-4, f"90-cell score drift: {sc90}"

    print("OK: Catalogue #9082 (SWET-Latin Nr. 302, 27 April 1921, German)")
    print("    Order 056 verified absent from targets/swet1921/pool.tsv and targets/swet1921_latin/orders.tsv")
    print(f"    Indicators: a={a}, b={b} (Order 056, w=21) | c={c}, e={e} (payload=314 digits = 14x21+20)")
    print(f"    Frozen 80-cell   : unmapped=7/157 | windows={w80} | de-modern.o4.ns={sc80:+.6f}")
    print(f"    Extended 90-cell : unmapped=1/157 | windows={w90} | de-modern.o4.ns={sc90:+.6f}")
    print(f"    Plaintext (80c)  : {pt80}")
    print(f"    Plaintext (90c)  : {pt90}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
