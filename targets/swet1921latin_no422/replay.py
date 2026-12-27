#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #9042 (swet1921latin_no422, Order 082, w=19).

Requires only Python 3 standard library + numpy, plus strictly external frozen assets from
cyphersolver_repo:
  - targets/swet1921/{decimal.txt, pool.tsv}
  - targets/swet1921_latin/{key.tsv, extended_key.tsv, orders.tsv}
  - lang/cache/de-modern.o4.ns.npy

Exits with status 0 iff Order 082 matches targets/swet1921/pool.tsv (and is absent from
targets/swet1921_latin/orders.tsv), opener 71357 is all-odd (SWET-Latin), the 6-group repeat
is verified and stripped, indicators match a=b=082 and c=e=226, frozen 80-cell output matches
decryption.txt byte-for-byte, extended_key.tsv confirms 35=c and 98=y, and external German
4-gram score matches.
"""
import os
import re
import sys
import numpy as np

ORDER_082 = [5, 0, 2, 6, 17, 18, 3, 10, 11, 14, 9, 15, 1, 7, 8, 13, 16, 12, 4]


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
        v = tbl.get(pr, "?") if pr.isdigit() else "?"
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

    # 0. Verify Order 082 matches Russian pool.tsv and is absent from swet1921_latin/orders.tsv
    pool_082 = None
    for ln in open(os.path.join(swet_dir, "pool.tsv"), encoding="utf-8").read().splitlines()[1:]:
        p = ln.split("\t")
        if p and p[0].strip() == "082":
            pool_082 = [int(x) for x in p[3].strip().split()]
            break
    assert pool_082 == ORDER_082, f"Order 082 mismatch with pool.tsv: {pool_082}"
    lat_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(lat_dir, "orders.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    assert "082" not in lat_codes, "Order 082 unexpectedly present in swet1921_latin/orders.tsv!"

    # 1. Load frozen decimal.txt and SWET-Latin tables
    dec = {
        t: str(r)
        for r, ln in enumerate(open(os.path.join(swet_dir, "decimal.txt"), encoding="utf-8"))
        for t in ln.strip().split()
    }
    tbl80 = load_key_tsv(os.path.join(lat_dir, "key.tsv"))
    tbl90 = load_key_tsv(os.path.join(lat_dir, "extended_key.tsv"))

    # 2. Load scan-verified transcription, strip exact 6-group repeat, pad 4-digit group 2475 -> 247?5
    tr = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    sec = tr.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{4,5}", sec)
    assert len(groups) == 58, f"Expected 58 groups, got {len(groups)}"
    assert groups[0] == "71357" and all(int(ch) % 2 == 1 for ch in groups[0]), "Opener 71357 must be ALL-ODD (SWET-Latin)"
    body = [g for g in groups[1:] if g != "00025"]
    assert body[5:11] == body[11:17], "Expected exact 6-group repeat at body[5:11] == body[11:17]"
    body = body[:11] + body[17:]
    assert len(body) == 50
    idx_short = body.index("2475")
    body[idx_short] = "247?5"

    early = "".join(g[2] for g in body[:10])
    late = "".join(body[-3:-1])  # 3750? 34186 (stacked 2 over 5 -> 37502 gives b=082)
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, c = lbl(early[:5]), lbl(early[5:])
    b_alt, e = lbl(late[:5].replace("?", "2")), lbl(late[5:])
    assert a == b_alt == "082", f"Order indicator mismatch: a={a}, b(2)={b_alt}"
    assert c == e == "226", f"Length indicator mismatch: c={c}, e={e}"

    chunks = [
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(body)
        if i not in (len(body) - 3, len(body) - 2)
    ]
    raw_digits = "".join(chunks)
    assert len(raw_digits) == 230 and raw_digits.endswith("0000"), f"Unexpected raw tail: {raw_digits[-6:]}"
    payload = raw_digits[:-4]
    assert len(payload) == 226

    # 3. Undo Order 082 (w=19, 11*19 + 17 = 226)
    W = 19
    H, rem = divmod(len(payload), W)
    grid = [""] * len(payload)
    pos = 0
    for col in ORDER_082:
        clen = H + (1 if col < rem else 0)
        for r in range(clen):
            grid[col + r * W] = payload[pos]
            pos += 1
    assert pos == len(payload)
    pairs = [grid[2 * i] + grid[2 * i + 1] for i in range(len(payload) // 2)]
    assert len(pairs) == 113

    # Independent extended_key.tsv confirmations: 35=c (abzac) and 98=y (rasschifrovyvaiutsia)
    assert pairs[74] == "35" and pairs[105] == "98"

    pt80 = "".join(tbl80.get(p, "?") if p.isdigit() else "?" for p in pairs)
    pt90 = "".join(tbl90.get(p, "?") if p.isdigit() else "?" for p in pairs)

    expected = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert pt80 == expected, "Frozen 80-cell output does not match decryption.txt!"
    assert pt80.count("?") == 8 and pt90.count("?") == 5
    assert "unleserlich" in pt80 and "abzac" in pt90 and "schifrovyvaiutsia" in pt90

    # 4. External German 4-gram scoring
    lp = np.load(os.path.join(repo, "lang", "cache", "de-modern.o4.ns.npy")).astype(np.float64)
    w80, sc80 = score_de_4gram(pairs, tbl80, lp)
    w90, sc90 = score_de_4gram(pairs, tbl90, lp)
    assert abs(sc80 - (-3.159069)) < 1e-4, f"80-cell score drift: {sc80}"
    assert abs(sc90 - (-3.640262)) < 1e-4, f"90-cell score drift: {sc90}"

    print("OK: Catalogue #9042 (SWET-Latin Nr. 422, 8 August 1921, German + Transliterated Russian)")
    print("    Order 082 verified against targets/swet1921/pool.tsv (absent from swet1921_latin/orders.tsv)")
    print(f"    Indicators: a={a}, b(37502)={b_alt} | c={c}, e={e} (payload=226 digits = 11x19+17)")
    print(f"    Frozen 80-cell   : unmapped=8/113 | windows={w80} | de-modern.o4.ns={sc80:+.6f}")
    print(f"    Extended 90-cell : unmapped=5/113 | windows={w90} | de-modern.o4.ns={sc90:+.6f}")
    print(f"    Plaintext (80c)  : {pt80}")
    print(f"    Plaintext (90c)  : {pt90}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
