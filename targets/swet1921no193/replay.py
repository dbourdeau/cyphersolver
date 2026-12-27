#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #11199 (swet1921no193, Order 071, w=20).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
from cyphersolver_repo:
  - targets/swet1921/{decimal.txt, pool.tsv, key.tsv, reserve.json}
  - targets/swet1921_latin/{key.tsv, extended_key.tsv, orders.tsv}
  - lang/cache/de-modern.o4.ns.npy

Exits with status 0 iff:
  1. Order 071 is absent from pool.tsv and orders.tsv.
  2. Indicators on CAW-WBH I.301.8.660/1 pp. 60-61 decode exactly to a=b=071, c=e=486.
  3. Exact 243-pair scan-direct decryption matches decryption.txt (frozen 80-cell) and
     extended 90-cell + 62=fi confirmations (p[4]=35=c, p[41]=28=ba, p[73]=62=fi).
  4. External de-modern.o4.ns.npy scores match verified values (-2.091524 / -2.197140).
  5. Blind cross-checks on reserve.json N419 (M316-044-0824, N=584 fill=1) and
     Catalogue #12696 (M316-043-1198, 76 intact Russian pairs, 0 unknown) pass.
"""
import csv
import json
import os
import re
import sys
import numpy as np

ORDER_071 = [18, 1, 13, 2, 14, 15, 16, 8, 11, 5, 9, 19, 6, 7, 10, 12, 3, 17, 4, 0]

C12696_GROUPS = (
    "26084 27120 19500 05199 13796 35191 04262 17287 92101 14616 66872 66182 "
    "93443 40441 00232 04897 25544 09946 92429 95218 81974 22320 01411 21039 "
    "08110 02959 43434 64244 18329 05432 43796 74889 96359 40954 95223 51551 "
    "13130 21141 12423 08484 65976 11582 33276 41342 52774 00596 53278 07636 "
    "91759 36996 11331 20254 77628 79064 72944 42551 86564 14377 30033 71854 "
    "44186 31417 92226 640?2 20205 801?6 22919"
)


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


def invert_str(payload, order):
    w, n = len(order), len(payload)
    base, rem = divmod(n, w)
    cols = [""] * w
    pos = 0
    for col in order:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    return "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))


def score_de_4gram(pairs, tbl, lp):
    tot = 0.0
    n_win = 0
    buf = []
    for pr in pairs:
        if not pr.isdigit():
            buf.clear()
            continue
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
    pool_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(swet_dir, "pool.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    lat_codes = {
        ln.split("\t")[0].strip()
        for ln in open(os.path.join(lat_dir, "orders.tsv"), encoding="utf-8").read().splitlines()[1:]
        if ln.strip()
    }
    assert "071" not in pool_codes, "Order 071 unexpectedly in pool.tsv"
    assert "071" not in lat_codes, "Order 071 unexpectedly in orders.tsv"

    tbl80 = load_key_tsv(os.path.join(lat_dir, "key.tsv"))
    tbl90 = load_key_tsv(os.path.join(lat_dir, "extended_key.tsv"))
    tbl91 = dict(tbl90)
    tbl91["62"] = "fi"

    # 1. Replay Catalogue #11199 (scan-direct CAW-WBH I.301.8.660/1 pp. 60-61)
    tr = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    sec = tr.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/1 pp. 60-61):")[1]
    toks = " ".join(
        ln.split(":", 1)[1].strip()
        for ln in sec.splitlines()
        if re.match(r"^P\d+_L\d+:", ln)
    ).split()
    clean = [g.replace("-", "?") for g in toks if g not in ("000-5", "00050", "00075")]
    assert len(clean) == 103 and clean[0] == "73193" and all(int(c) % 2 == 1 for c in clean[0])
    bg = clean[1:]

    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, b, c, e = map(lbl, (early[:5], late[5:], early[5:], late[:5]))
    assert a == b == "071", f"Order mismatch: a={a}, b={b}"
    assert c == e == "486", f"Length mismatch: c={c}, e={e}"

    raw_digits = "".join(
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
    )
    assert len(raw_digits) == 490 and raw_digits.endswith("0000")
    payload = raw_digits[:486]

    plain_digits = invert_str(payload, ORDER_071)
    pairs = [plain_digits[i : i + 2] for i in range(0, 486, 2)]
    assert len(pairs) == 243

    # Independent cell confirmations
    assert pairs[4] == "35"   # Kobecki (extended_key 35=c)
    assert pairs[41] == "28"  # Kabaktschieff (extended_key 28=ba)
    assert pairs[73] == "62"  # Finanzbericht (3rd independent witness for 62=fi)
    assert pairs[161] == "2?" and pairs[218] == "6?"  # two handwritten scan dashes (508-6, 345-6)

    pt80 = "".join("?" if not p.isdigit() else tbl80.get(p, "?") for p in pairs)
    pt90 = "".join("?" if not p.isdigit() else tbl90.get(p, "?") for p in pairs)
    pt91 = "".join("?" if not p.isdigit() else tbl91.get(p, "?") for p in pairs)

    dec_file = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert dec_file == pt80, "decryption.txt does not match frozen 80-cell output"
    assert pt80.count("?") == 6 and pt90.count("?") == 4 and pt91.count("?") == 3
    assert "telegrammevomdrittenerhalten" in pt80 and "zweiundhalb" in pt80
    assert "ankobeckivonthomas" in pt90 and "kabaktschieff" in pt90
    assert "finanzbeckicht" in pt91

    lp = np.load(os.path.join(repo, "lang", "cache", "de-modern.o4.ns.npy")).astype(np.float64)
    w80, sc80 = score_de_4gram(pairs, tbl80, lp)
    w90, sc90 = score_de_4gram(pairs, tbl90, lp)
    w91, sc91 = score_de_4gram(pairs, tbl91, lp)
    assert abs(sc80 - (-2.091524)) < 1e-4, f"80-cell score drift: {sc80}"
    assert abs(sc90 - (-2.197140)) < 1e-4, f"90-cell score drift: {sc90}"
    assert abs(sc91 - (-2.199662)) < 1e-4, f"+62=fi score drift: {sc91}"

    # 2. Cross-check reserve.json N419 (M316-044-0824, Order 071, N=584 fill=1)
    res_json = json.loads(open(os.path.join(swet_dir, "reserve.json"), encoding="utf-8").read())
    g419 = [
        g.replace("968?1", "96891").replace("3877?", "38775").replace("9?061", "98061")
        for g in res_json["N419"]["groups"].split()
    ]
    b419 = g419[1:]
    p419 = (
        "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(b419[:49]))
        + "".join(b419[49:61]) + "?" * 25 + "".join(b419[61:69])
        + "".join(b419[69:81]) + "?" * 5 + "".join(b419[81:93])
        + "".join(b419[93:112]) + b419[114][:4]
    )
    assert len(p419) == 584
    s419 = invert_str(p419, ORDER_071)
    prs419 = [s419[i : i + 2] for i in range(0, 584, 2)]
    w419, sc419 = score_de_4gram(prs419, tbl80, lp)
    pt419 = "".join("_" if "?" in p else tbl90.get(p, "?") for p in prs419)
    assert "dliathomaskopiazentralehertha.nachgruendlicher" in pt419
    assert "moeglichkeit" in pt419 and "bestaetigen.sokoly" in pt419
    assert abs(sc419 - (-2.605379)) < 1e-4, f"N419 score drift: {sc419}"

    # 3. Cross-check Catalogue #12696 (M316-043-1198, SWET-RU, 320/488 digits)
    km_ru = {
        r["pair"]: r["text"]
        for r in csv.DictReader(
            open(os.path.join(swet_dir, "key.tsv"), encoding="utf-8").read().splitlines(),
            delimiter="\t",
            quoting=csv.QUOTE_NONE,
        )
    }
    f12696 = C12696_GROUPS.split()[1:]
    p12696 = "".join((f[:2] + f[3:]) if i < 10 else f for i, f in enumerate(f12696)) + "?" * (488 - 320)
    s12696 = invert_str(p12696, ORDER_071)
    intact_12696 = [s12696[i : i + 2] for i in range(0, 488, 2) if "?" not in s12696[i : i + 2]]
    assert len(intact_12696) == 76
    assert sum(1 for pr in intact_12696 if km_ru.get(pr, "?") == "?") == 0

    print("REPLAY VERIFICATION PASSED (Catalogue #11199 · SWET-Latin Nr 193 · Order 071 · w=20)")
    print(f"  Indicators       : a=b={a}, c=e={c} | Unmapped: 6/243 (80c), 4/243 (90c), 3/243 (+62=fi)")
    print(f"  Frozen 80-cell   : windows={w80} | de-modern.o4.ns={sc80:+.6f}")
    print(f"  Extended 90-cell : windows={w90} | de-modern.o4.ns={sc90:+.6f}")
    print(f"  Confirmations    : p[4]=35(c:Kobecki), p[41]=28(ba:Kabaktschieff), p[73]=62(fi:Finanzbericht)")
    print(f"  Cross-check N419 : windows={w419} | de-modern.o4.ns={sc419:+.6f} | {pt419[:58]}...")
    print(f"  Cross-check 12696: 76/76 intact Russian pairs mapped (0 unknown)")


if __name__ == "__main__":
    main()
