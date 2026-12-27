#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #11247 (swet1921latin_no381, Order 011, w=26).

Requires only Python 3 standard library + numpy, plus strictly external frozen assets from
cyphersolver_repo:
  - targets/swet1921/{decimal.txt, pool.tsv}
  - targets/swet1921_latin/{key.tsv, extended_key.tsv, orders.tsv}
  - lang/cache/de-modern.o4.ns.npy

Exits with status 0 iff Order 011 matches targets/swet1921/pool.tsv verbatim and is absent from
targets/swet1921_latin/orders.tsv (first SWET-Latin application of Order 011), opener 79133 is
all-odd (SWET-Latin), indicators match (early a=010 [1-digit slip], late b=011, length c=e=562),
frozen 80-cell output matches decryption.txt byte-for-byte (237/281 mapped), extended_key.tsv
maps 241/281 pairs, and external German 4-gram scores match.
"""
import os
import re
import sys
import numpy as np

ORDER_011 = [4, 12, 19, 23, 25, 10, 0, 14, 21, 1, 15, 7, 18, 24, 3, 11, 8, 9, 22, 6, 17, 16, 2, 5, 13, 20]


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
            and os.path.isfile(os.path.join(c, "targets", "swet1921", "pool.tsv"))
        ):
            return c
    raise FileNotFoundError("Could not locate cyphersolver_repo; pass its path as argv[1].")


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

    # 0. Assert Order 011 matches targets/swet1921/pool.tsv and is absent from targets/swet1921_latin/orders.tsv
    pool_011 = None
    for ln in open(os.path.join(swet_dir, "pool.tsv"), encoding="utf-8").read().splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 4 and p[0].strip() == "011":
            pool_011 = [int(x) for x in re.findall(r"\d+", p[3])]
    assert pool_011 == ORDER_011, f"Order 011 mismatch vs pool.tsv: {pool_011}"
    lat_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(lat_dir, "orders.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    assert "011" not in lat_codes, "Order 011 unexpectedly present in swet1921_latin/orders.tsv!"

    # 1. Load frozen decimal.txt and SWET-Latin tables
    dec = {
        t: str(r)
        for r, ln in enumerate(open(os.path.join(swet_dir, "decimal.txt"), encoding="utf-8"))
        for t in ln.strip().split()
    }
    tbl80 = load_key_tsv(os.path.join(lat_dir, "key.tsv"))
    tbl90 = load_key_tsv(os.path.join(lat_dir, "extended_key.tsv"))

    # 2. Parse scan-verified transcription, verify opener & indicators, mask the 7 lost groups
    tr = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    sec = tr.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{5}", sec)
    assert len(groups) == 115, f"Expected 115 groups, got {len(groups)}"
    assert groups[0] == "79133", f"Unexpected opener {groups[0]}"
    assert all(int(ch) % 2 == 1 for ch in groups[0]), "Opener 79133 must be ALL-ODD (SWET-Latin)"

    segs, cur = [], []
    for g in groups[1:]:
        if g in ("00025", "00060", "00075", "00900"):
            segs.append(cur)
            cur = []
        else:
            cur.append(g)
    segs.append(cur)
    assert [len(x) for x in segs] == [24, 25, 18, 25, 18], f"Unexpected counter segment lengths: {[len(x) for x in segs]}"

    # Counter-proved 7-group loss between 00060 (00050 slot) and 00075, masked at offset 16
    body = segs[0] + segs[1] + segs[2][:16] + ["?????"] * 7 + segs[2][16:] + segs[3] + segs[4]
    assert len(body) == 117

    early = "".join(g[2] for g in body[:10])
    late = "".join(body[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[:5], early[5:], late[5:]))  # Moscow->Berlin convention: [order, length] in both early & late
    assert a == "010" and b == "011", f"Unexpected order indicators: a={a}, b={b}"
    assert c == e == "562", f"Length indicator mismatch: c={c}, e={e}"

    chunks = [
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(body)
        if i not in (len(body) - 3, len(body) - 2)
    ]
    raw_digits = "".join(chunks)
    assert len(raw_digits) == 565 and raw_digits.endswith("000"), f"Unexpected raw tail: {raw_digits[-5:]}"
    payload = raw_digits[:562]
    assert len(payload) == 562

    # 3. Apply Order 011 (w=26, 21*26 + 16 = 562)
    W = 26
    H, rem = divmod(len(payload), W)
    grid = [""] * len(payload)
    pos = 0
    for col in ORDER_011:
        clen = H + (1 if col < rem else 0)
        for r in range(clen):
            grid[col + r * W] = payload[pos]
            pos += 1
    assert pos == len(payload)
    plain_digits = "".join(grid)
    pairs = [plain_digits[i : i + 2] for i in range(0, len(plain_digits), 2)]
    assert len(pairs) == 281

    pt80 = "".join(tbl80.get(p, "?") for p in pairs)
    pt90 = "".join(tbl90.get(p, "?") for p in pairs)
    expected = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert pt80 == expected, "Frozen 80-cell output does not match decryption.txt!"
    assert "daeumigkopiean" in pt80 and "sinowjew" in pt80 and "mitteilen" in pt80

    # 4. External German 4-gram scoring
    lp = np.load(os.path.join(repo, "lang", "cache", "de-modern.o4.ns.npy")).astype(np.float64)
    w80, sc80 = score_de_4gram(pairs, tbl80, lp)
    w90, sc90 = score_de_4gram(pairs, tbl90, lp)
    assert abs(sc80 - (-3.295240)) < 1e-4, f"80-cell score drift: {sc80}"
    assert abs(sc90 - (-3.322150)) < 1e-4, f"90-cell score drift: {sc90}"

    print("OK: Catalogue #11247 (SWET-Latin Nr. 381, 27 July 1921, German)")
    print("    Order 011 verified against targets/swet1921/pool.tsv and absent from swet1921_latin/orders.tsv")
    print(f"    Indicators: a={a} (1-digit slip), b={b} (Order 011, w=26) | c={c}, e={e} (payload=562 = 21x26+16)")
    print(f"    Frozen 80-cell   : mapped={281 - pt80.count('?')}/281 | windows={w80} | de-modern.o4.ns={sc80:+.6f}")
    print(f"    Extended 90-cell : mapped={281 - pt90.count('?')}/281 | windows={w90} | de-modern.o4.ns={sc90:+.6f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
