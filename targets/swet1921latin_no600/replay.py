#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #9002 (swet1921latin_no600, Order 041, w=24).

Requires only Python 3 standard library + numpy, plus strictly external frozen assets from
cyphersolver_repo:
  - targets/swet1921/{decimal.txt, pool.tsv}
  - targets/swet1921no598/replay.py (source of Russian SWET Order 041, w=24)
  - targets/swet1921_latin/{key.tsv, extended_key.tsv, orders.tsv}
  - lang/cache/de-modern.o4.ns.npy

Exits with status 0 iff Order 041 matches targets/swet1921no598/replay.py verbatim and is
absent from both targets/swet1921/pool.tsv and targets/swet1921_latin/orders.tsv (first
SWET-Latin application of Order 041), opener 75737 is all-odd (SWET-Latin), four-way
indicators agree exactly (a = b = 041, c = e = 828), frozen 80-cell output matches
decryption.txt byte-for-byte (403/414 dinomes mapped), extended_key.tsv maps 408/414
dinomes, and external German 4-gram scores match.
"""
import os
import re
import sys
import numpy as np

ORDER_041 = [1, 10, 17, 20, 3, 6, 2, 11, 18, 8, 15, 23, 13, 19, 5, 21, 0, 9, 16, 4, 7, 12, 14, 22]


def find_repo_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    cands = [
        os.path.join(here, "..", ".."),
        os.path.join(os.path.expanduser("~"), ".gemini", "antigravity", "scratch", "cyphersolver_repo"),
    ]
    if len(sys.argv) > 1:
        cands.insert(0, sys.argv[1])
    for c in cands:
        if (
            os.path.isfile(os.path.join(c, "lang", "cache", "de-modern.o4.ns.npy"))
            and os.path.isfile(os.path.join(c, "targets", "swet1921_latin", "key.tsv"))
            and os.path.isfile(os.path.join(c, "targets", "swet1921no598", "replay.py"))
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
    no598_path = os.path.join(repo, "targets", "swet1921no598", "replay.py")

    # 0. Assert Order 041 matches targets/swet1921no598/replay.py and is absent from pool.tsv & swet1921_latin/orders.tsv
    txt598 = open(no598_path, encoding="utf-8").read()
    order_598 = None
    for m in re.finditer(r"\[([0-9,\s]+)\]", txt598):
        nums = [int(x) for x in m.group(1).split(",") if x.strip().isdigit()]
        if len(nums) == 24 and sorted(nums) == list(range(24)):
            order_598 = nums
            break
    assert order_598 == ORDER_041, f"Order 041 mismatch vs targets/swet1921no598: {order_598}"

    pool_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(swet_dir, "pool.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    assert "041" not in pool_codes, "Order 041 unexpectedly present in targets/swet1921/pool.tsv!"
    lat_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(lat_dir, "orders.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    assert "041" not in lat_codes, "Order 041 unexpectedly present in targets/swet1921_latin/orders.tsv!"

    # 1. Load frozen decimal.txt and SWET-Latin tables
    dec = {
        t: str(r)
        for r, ln in enumerate(open(os.path.join(swet_dir, "decimal.txt"), encoding="utf-8"))
        for t in ln.strip().split()
    }
    tbl80 = load_key_tsv(os.path.join(lat_dir, "key.tsv"))
    tbl90 = load_key_tsv(os.path.join(lat_dir, "extended_key.tsv"))

    # 2. Parse scan-verified transcription, verify opener, deduplicate L05 g1-g2, align 4-digit L12 g4
    tr = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    sec = tr.split("Ciphertext groups:")[1].split("Signature:")[0]
    toks = re.findall(r"[0-9?]{4,5}", sec)
    assert len(toks) == 178, f"Expected 178 tokens, got {len(toks)}"
    assert toks[0] == "75737", f"Unexpected opener {toks[0]}"
    assert all(int(ch) % 2 == 1 for ch in toks[0]), "Opener 75737 must be ALL-ODD (SWET-Latin)"

    body, prev = [], None
    for g in toks[1:]:
        if g in ("0025", "00?0", "00075", "00100", "00125", "00150"):
            continue
        if g == "58089" and prev == "58089":
            continue
        prev = g
        body.append("4?870" if g == "4870" else g)
    assert len(body) == 170, f"Expected 170 body groups, got {len(body)}"

    # Berlin -> Moscow SWET indicator convention: early = [order(5), length(5)], late = [length(5), order(5)]
    early = "".join(g[2] for g in body[:10])
    late = body[-3] + body[-2]
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[5:], early[5:], late[:5]))
    assert a == b == "041", f"Order indicator mismatch: a={a}, b={b}"
    assert c == e == "828", f"Length indicator mismatch: c={c}, e={e}"

    raw = "".join(
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(body)
        if i not in (len(body) - 3, len(body) - 2)
    )
    assert len(raw) == 830 and raw.endswith("00"), f"Unexpected raw length {len(raw)} or tail {raw[-5:]}"
    payload = raw[:-2]
    assert len(payload) == 828

    # 3. Apply frozen 24-column Order 041 (828 = 34 * 24 + 12)
    w = 24
    h, rem = divmod(len(payload), w)
    grid = [""] * len(payload)
    pos = 0
    for col in ORDER_041:
        col_len = h + (1 if col < rem else 0)
        for r in range(col_len):
            grid[col + r * w] = payload[pos]
            pos += 1
    plain_d = "".join(grid)
    pairs = [plain_d[i : i + 2] for i in range(0, len(plain_d), 2)]
    assert len(pairs) == 414

    pt80 = "".join(tbl80.get(pr, "?") for pr in pairs)
    pt90 = "".join(tbl90.get(pr, "?") for pr in pairs)
    mapped80 = sum(1 for pr in pairs if tbl80.get(pr, "?") != "?")
    mapped90 = sum(1 for pr in pairs if tbl90.get(pr, "?") != "?")
    assert mapped80 == 403 and mapped90 == 408, f"Unexpected mapped counts: {mapped80}, {mapped90}"

    expected = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert pt80 == expected, "Frozen 80-cell plaintext does not match decryption.txt!"

    # 4. Verify external German 4-gram scores (lang/cache/de-modern.o4.ns.npy)
    lp = np.load(os.path.join(repo, "lang", "cache", "de-modern.o4.ns.npy")).astype(np.float64)
    n80, sc80 = score_de_4gram(pairs, tbl80, lp)
    n90, sc90 = score_de_4gram(pairs, tbl90, lp)
    assert abs(sc80 - (-2.718539)) < 1e-4, f"Unexpected 80c score {sc80}"
    assert abs(sc90 - (-2.791289)) < 1e-4, f"Unexpected 90c score {sc90}"

    print("OK: Catalogue #9002 (swet1921latin_no600) verified cleanly!")
    print(f"    Opener: 75737 (ALL-ODD SWET-Latin) | Indicators: a={a}, b={b} (Order 041, w=24) | c={c}, e={e} (828 digits = 414 dinomes)")
    print(f"    Mapped dinomes: {mapped80}/414 (80-cell key.tsv) | {mapped90}/414 (90-cell extended_key.tsv)")
    print(f"    External German 4-gram (de-modern.o4.ns.npy): 80c={sc80:+.6f} ({n80} win) | 90c={sc90:+.6f} ({n90} win)")


if __name__ == "__main__":
    main()
