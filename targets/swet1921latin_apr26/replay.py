#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #12679 (swet1921latin_apr26, Order 059, w=23).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
from cyphersolver_repo:
  - targets/swet1921/{decimal.txt, pool.tsv}
  - targets/swet1921_latin/{key.tsv, extended_key.tsv}
  - lang/cache/de-modern.o4.ns.npy

Exits with status 0 iff all indicator checks, Block 3 surplus-group checks, pool.tsv
agreement, exact 408-pair decryption under both frozen 80-cell and extended 90-cell tables,
independent confirmations of 62=fi/93=x/27=ph/30=im/75=su, and external German 4-gram
scores match the verified values.
"""
import os
import re
import sys
import numpy as np

ORDER_059 = [0, 19, 2, 10, 11, 14, 22, 7, 17, 12, 20, 5, 8, 13, 16, 18, 21, 3, 4, 1, 9, 15, 6]
DROP_INDICES = (50, 55)  # body[50]=55195 (near-dup of 50095), body[55]=54107 (dup of 54107)


def find_repo_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    cands = [
        os.path.join(here, "..", ".."),
        r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo",
    ]
    if len(sys.argv) > 1:
        cands.insert(0, sys.argv[1])
    for c in cands:
        if os.path.isfile(os.path.join(c, "lang", "cache", "de-modern.o4.ns.npy")) and os.path.isfile(
            os.path.join(c, "targets", "swet1921_latin", "key.tsv")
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

    dec = {
        t: str(r)
        for r, ln in enumerate(open(os.path.join(swet_dir, "decimal.txt"), encoding="utf-8"))
        for t in ln.strip().split()
    }
    pool_059 = None
    for line in open(os.path.join(swet_dir, "pool.tsv"), encoding="utf-8").read().splitlines()[1:]:
        parts = line.split("\t")
        if parts and parts[0].strip() == "059":
            pool_059 = [int(x) for x in parts[3].strip().split()]
            break
    assert pool_059 == ORDER_059, f"Order 059 mismatch with pool.tsv: {pool_059}"

    tbl80 = load_key_tsv(os.path.join(lat_dir, "key.tsv"))
    tbl90 = load_key_tsv(os.path.join(lat_dir, "extended_key.tsv"))
    tbl92 = dict(tbl90)
    tbl92["62"] = "fi"
    tbl92["93"] = "x"

    tr = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    sec = tr.split("Verbatim Ciphertext (from WWI Cipher Repository witness):")[1]
    sec = re.sub(r"[\[\]]", "", sec)
    grps = [t[:5] for t in sec.split() if re.fullmatch(r"[0-9]{5,6}", t)]
    clean = [g for g in grps if not (g.startswith("00") and int(g) in (25, 50, 75, 100, 125, 150, 175))]
    assert clean[0] == "79153" and all(int(c) % 2 == 1 for c in clean[0])
    body = clean[1:]
    assert len(body) == 170
    assert body[50] == "55195" and body[54] == "54107" and body[55] == "54107"

    early = "".join(g[2] for g in body[:10])
    late = "".join(body[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[5:], early[5:], late[:5]))
    assert a == b == "059", f"Order mismatch: a={a}, b={b}"
    assert e == "816" and c == "316", f"Unexpected length indicators: c={c}, e={e}"

    bg = [g for i, g in enumerate(body) if i not in DROP_INDICES]
    chunks = [
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
    ]
    raw_digits = "".join(chunks)
    assert len(raw_digits) == 820 and raw_digits.endswith("0000")
    payload = raw_digits[:816]

    # Ragged columnar transposition decrypt (w=23, N=816 -> 11 cols of len 36, 12 cols of len 35)
    w = 23
    base, rem = divmod(len(payload), w)
    cols = [""] * w
    pos = 0
    for col in ORDER_059:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    plain_digits = "".join(
        cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c])
    )
    pairs = [plain_digits[i : i + 2] for i in range(0, 816, 2)]
    assert len(pairs) == 408

    # Verify independent cell confirmations at exact pair indices
    assert pairs[101] == "62"  # offizioese
    assert pairs[318] == "93"  # Felix
    assert pairs[160] == "30"  # beschimpft
    assert pairs[293] == "75"  # Freilassung
    assert pairs[303] == "27" and pairs[392] == "27"  # telegraphische / telegraphisch

    pt80 = "".join(tbl80.get(p, "?") for p in pairs)
    pt90 = "".join(tbl90.get(p, "?") for p in pairs)
    pt92 = "".join(tbl92.get(p, "?") for p in pairs)

    dec_file = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert dec_file == pt80, "decryption.txt does not match exact frozen 80-cell output"
    assert pt80.count("?") == 9
    assert pt90.count("?") == 4
    assert pt92.count("?") == 2
    assert "wolfftelegraphenbuero" in pt80 and pt80.endswith("bestaetigen.thomas")
    assert "beschimpft" in pt90 and "freilassung" in pt90
    assert "offizioese" in pt92 and "felixkoenenabreisen" in pt92

    lp = np.load(os.path.join(repo, "lang", "cache", "de-modern.o4.ns.npy")).astype(np.float64)
    w80, sc80 = score_de_4gram(pairs, tbl80, lp)
    w90, sc90 = score_de_4gram(pairs, tbl90, lp)
    w92, sc92 = score_de_4gram(pairs, tbl92, lp)
    assert abs(sc80 - (-2.244821)) < 1e-4, f"80-cell score drift: {sc80}"
    assert abs(sc90 - (-2.278823)) < 1e-4, f"90-cell score drift: {sc90}"
    assert abs(sc92 - (-2.324803)) < 1e-4, f"92-cell score drift: {sc92}"

    print("REPLAY VERIFICATION PASSED (Catalogue #12679 · SWET-Latin Nr 291 · Order 059 · w=23)")
    print(f"  Indicators: a=b={a}, c={c} (slip), e={e} | Block 3 drops: (50:55195, 55:54107)")
    print(f"  Frozen 80-cell   : unmapped=9/408  | windows={w80} | de-modern.o4.ns={sc80:+.6f}")
    print(f"  Extended 90-cell : unmapped=4/408  | windows={w90} | de-modern.o4.ns={sc90:+.6f}")
    print(f"  Confirmed 92-cell: unmapped=2/408  | windows={w92} | de-modern.o4.ns={sc92:+.6f}")
    print(f"  Confirmations    : p[101]=62(fi), p[318]=93(x), p[160]=30(im), p[293]=75(su), p[303,392]=27(ph)")
    print(f"  Plaintext (90c)  : {pt90[:115]} ... {pt90[-65:]}")


if __name__ == "__main__":
    main()
