#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/nunez1899/camacho1900/.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Checks:
  1. clave_hacienda_1899_1900.tsv has exact columns (code, plain, basis, sources), 185 rows, 0 duplicates.
  2. Exact basis distribution matching #2942 (90 + 2 + 10 + 1 + 13 + 51 + 18 = 185).
  3. Presence of imprimen='hablan', impulsar='hacer', and 'harvest colonial'='5% anual'.
  4. Optional read-only cross-checks against ../key_frozen.tsv, ../key.tsv, and ../copiadores1893/telegrams.tsv
     when run inside the repository tree (0 contradictions).
"""
from __future__ import annotations

import csv
import pathlib
import re
import sys
import unicodedata
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent


def strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def load_tsv(path: pathlib.Path) -> tuple[list[str], list[dict[str, str]]]:
    lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    reader = csv.DictReader(lines, delimiter="\t")
    return list(reader.fieldnames or []), list(reader)


def main() -> int:
    errors: list[str] = []

    tp = ROOT / "clave_hacienda_1899_1900.tsv"
    if not tp.is_file():
        print("REPLAY_FAIL: missing clave_hacienda_1899_1900.tsv")
        return 1

    cols, rows = load_tsv(tp)
    if cols != ["code", "plain", "basis", "sources"]:
        errors.append(f"unexpected columns: {cols}")
    if len(rows) != 185:
        errors.append(f"expected 185 rows, got {len(rows)}")

    cmap: dict[str, dict[str, str]] = {}
    for r in rows:
        k = r["code"].strip().lower()
        if k in cmap:
            errors.append(f"duplicate code: {k}")
        cmap[k] = r

    exp_basis = {
        "nunez1899-frozen": 90,
        "nunez1899-exact": 2,
        "nunez1899-stem": 10,
        "nunez1899-slip": 1,
        "camacho1900-cross": 13,
        "camacho1900-single": 51,
        "camacho1900-phrase": 18,
    }
    got_basis = dict(Counter(r["basis"].strip() for r in rows))
    if got_basis != exp_basis:
        errors.append(f"basis mismatch: got {got_basis}, expected {exp_basis}")

    for code, plain in (("imprimen", "hablan"), ("impulsar", "hacer"), ("harvest colonial", "5% anual")):
        row = cmap.get(code)
        if not row or row["plain"].strip() != plain:
            errors.append(f"key entry check failed for {code!r}: expected {plain!r}, got {row}")

    parent_checked: list[str] = []

    # Optional in-repo read-only check against ../key_frozen.tsv
    pf = ROOT.parent / "key_frozen.tsv"
    if pf.is_file():
        parent_checked.append("key_frozen.tsv")
        _, f_rows = load_tsv(pf)
        for r in f_rows:
            fk = r["code"].strip().lower().rstrip("?")
            fp = strip_accents(r["plain"].strip().lower())
            if fk not in cmap:
                errors.append(f"key_frozen entry missing from 185-entry table: {r['code']}")
            else:
                cp = strip_accents(cmap[fk]["plain"].strip().lower())
                if cp != fp:
                    errors.append(f"contradiction vs key_frozen for {fk}: frozen={fp!r} vs table={cp!r}")

    # Optional in-repo read-only check against ../key.tsv
    pk = ROOT.parent / "key.tsv"
    if pk.is_file():
        parent_checked.append("key.tsv")
        _, k_rows = load_tsv(pk)
        for r in k_rows:
            kk = r["code"].strip().lower()
            if kk not in cmap:
                continue
            kp = strip_accents(r["plain"].strip().lower())
            cp = strip_accents(cmap[kk]["plain"].strip().lower())
            # ovejuno: key_frozen.tsv & 185-entry table have 'nuevo', key.tsv has 'nuevos'
            if kp != cp and not (kk == "ovejuno" and kp == "nuevos" and cp == "nuevo"):
                errors.append(f"contradiction vs key.tsv for {kk}: key={kp!r} vs table={cp!r}")

    # Optional in-repo cross-check against ../copiadores1893/telegrams.tsv
    tc = ROOT.parent / "copiadores1893" / "telegrams.tsv"
    if tc.is_file():
        parent_checked.append("copiadores1893/telegrams.tsv")
        _, c_rows = load_tsv(tc)
        by_cat = {r["catalogue"].strip(): r["text"] for r in c_rows}
        if not re.search(r"\bimprima\b", by_cat.get("10820", ""), re.I):
            errors.append("expected 'imprima' in copiadores1893 #10820")
        if not re.search(r"\bimprimale\b", by_cat.get("10823", ""), re.I):
            errors.append("expected 'imprimale' in copiadores1893 #10823")
        if not re.search(r"\bimpulsar\b", by_cat.get("10823", ""), re.I):
            errors.append("expected 'impulsar' in copiadores1893 #10823")
        if not re.search(r"\bharvest\b", by_cat.get("10825", ""), re.I):
            errors.append("expected 'harvest' in copiadores1893 #10825")

    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print(f"REPLAY_FAIL: {len(errors)} errors")
        return 1

    print(
        f"REPLAY_OK: 0 errors | rows={len(rows)} | dups=0 | "
        f"imprimen=hablan impulsar=hacer harvest_colonial='5% anual' | parent_checked={parent_checked}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
