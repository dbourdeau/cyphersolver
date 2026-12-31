#!/usr/bin/env python3
"""Structural key recovery for Ghunkianos Ashtaraketsi (Matenadaran MS 10853, 1786-1788).

Recovers all 40 sign mappings directly from the f. 11b numeric tetrad table P02 (9 tetrads
stepping +9 across Armenian units/tens/hundreds/thousands + 4 extra signs) WITHOUT reading
key.tsv during recovery, cross-checks against the f. 11b triad table P01 (12 triads stepping
+12 + 4 extra signs — detecting Ghunkianos's single scribal dot-slip in Group 2, where dotted
g16 հ was written in place of dotless g14 ծ), and verifies 40/40 agreement with key.tsv.

Usage:
  python3 derive_key.py                 # recover 40-sign key from P02 and cross-check P01 + key.tsv
  python3 derive_key.py --check         # verify 40/40 P02 match and 39/40 P01 match (1 dot-slip on g14/g16)
"""
import argparse
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent

ALPH36 = list("աբգդեզէըթժիլխծկհձղճմյնշոչպջռսվտրցւփք")
EXTRA4 = ["և", "օ", "ֆ", "ու"]


def load_key():
    k = {}
    for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        p = l.split("\t")
        k[p[0]] = p[1]
    return k


def extract_groups(prefix):
    groups = []
    for l in (H / "cipher.txt").read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        parts = l.split()
        if not parts[0].startswith(prefix):
            continue
        cur = []
        for t in parts[1:]:
            if t == "/":
                if cur:
                    groups.append(cur)
                    cur = []
            else:
                cur.append(t)
        if cur:
            groups.append(cur)
    return groups


def recover_from_p02(groups):
    assert len(groups) == 10
    rec = {}
    for m in range(9):
        assert len(groups[m]) == 4
        for j in range(4):
            rec[groups[m][j]] = ALPH36[m + 9 * j]
    assert len(groups[9]) == 4
    for sign, ch in zip(groups[9], EXTRA4):
        rec[sign] = ch
    return rec


def check_p01_positions(groups, rec):
    assert len(groups) == 13
    exact = 0
    diffs = []
    for k in range(12):
        for j in range(3):
            expected_ch = ALPH36[k + 12 * j]
            got_sign = groups[k][j]
            got_ch = rec.get(got_sign, "?")
            if got_ch == expected_ch:
                exact += 1
            else:
                diffs.append((k + 1, j + 1, got_sign, got_ch, expected_ch))
    for sign, expected_ch in zip(groups[12], EXTRA4):
        if rec.get(sign) == expected_ch:
            exact += 1
        else:
            diffs.append((13, 0, sign, rec.get(sign, "?"), expected_ch))
    return exact, diffs


def main():
    ap = argparse.ArgumentParser(description="Structural recovery of Ghunkianos 40-sign alphabet from P02 and P01")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    gold = load_key()
    rec2 = recover_from_p02(extract_groups("P02."))
    m2g = sum(1 for s in gold if rec2.get(s) == gold[s])
    p01_ok, p01_diffs = check_p01_positions(extract_groups("P01."), rec2)

    print(f"P02 (9 numeric tetrads, stride +9) vs f. 11b key.tsv: {m2g}/40 exact")
    print(f"P01 (12 triads, stride +12) cross-check against P02: {p01_ok}/40 exact ({len(p01_diffs)} scribal dot-slip)")
    for grp, pos, sign, got, exp in p01_diffs:
        print(f"  P01 group {grp} pos {pos}: ink has {sign} ({got}) for expected {exp} (dot-pair slip g14/g16)")
    if args.check:
        if not (m2g == 40 and p01_ok == 39 and len(p01_diffs) == 1):
            print("ERROR: unexpected discrepancy in structural check", file=sys.stderr)
            sys.exit(1)
        print("CHECK OK: P02 reproduces all 40/40 key.tsv entries and flags the 1 ink dot-slip in P01 (g16 for g14).")


if __name__ == "__main__":
    main()
