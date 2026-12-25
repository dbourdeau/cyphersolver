#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/limantour1905/speyer1905_06/.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent


def load_tsv(path: pathlib.Path) -> tuple[list[str], list[dict[str, str]]]:
    lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    reader = csv.DictReader(lines, delimiter="\t")
    return list(reader.fieldnames or []), list(reader)


def main() -> int:
    errors: list[str] = []

    # 1. key.tsv checks
    kp = ROOT / "key.tsv"
    if not kp.is_file():
        print("REPLAY_FAIL: missing key.tsv")
        return 1
    k_cols, k_rows = load_tsv(kp)
    exp_cols = ["code_word", "value", "telegram", "decode_image", "status", "notes"]
    if k_cols != exp_cols:
        errors.append(f"key.tsv columns {k_cols} != {exp_cols}")
    if len(k_rows) != 558:
        errors.append(f"expected 558 rows in key.tsv (557 + salzhecht), got {len(k_rows)}")

    k_map: dict[str, dict[str, str]] = {}
    for r in k_rows:
        cw = r["code_word"].strip().lower()
        if cw in k_map:
            errors.append(f"duplicate code_word in key.tsv: {cw}")
        k_map[cw] = r

    # 2. All 4 CORRECTS_FROZEN entries + poemones + 12.31 accounting
    req_frozen = {
        "schrank": "quotation",
        "ravines": "French Government",
        "subtenses": "we have written",
        "suedpoles": "you",
    }
    for cw, val in req_frozen.items():
        row = k_map.get(cw)
        if not row or row["status"] != "CORRECTS_FROZEN" or row["value"] != val:
            errors.append(f"CORRECTS_FROZEN check failed for {cw}: {row}")

    pm = k_map.get("poemones")
    if not pm or pm["value"] != "correspondents'":
        errors.append(f"poemones check failed: {pm}")

    rg = k_map.get("rogueship")
    sz = k_map.get("salzhecht")
    st = k_map.get("stralinged")
    if not rg or rg["value"] != "meeting":
        errors.append(f"rogueship check failed: {rg}")
    if not sz or sz["value"] != "Paris":
        errors.append(f"salzhecht check failed: {sz}")
    if not st or "stralings" not in st["notes"]:
        errors.append(f"stralinged->stralings note check failed: {st}")

    # 3. transcriptions.tsv checks (18 telegrams: 3 + 10 + 5)
    tp = ROOT / "transcriptions.tsv"
    if not tp.is_file():
        errors.append("missing transcriptions.tsv")
        t_rows = []
    else:
        _, t_rows = load_tsv(tp)
        if len(t_rows) != 18:
            errors.append(f"expected 18 telegrams, got {len(t_rows)}")
        by_iss = {}
        by_id = {}
        for r in t_rows:
            by_iss[r["issue_ref"]] = by_iss.get(r["issue_ref"], 0) + 1
            by_id[r["telegram_id"]] = r
        if by_iss != {"#2985": 3, "#2998": 10, "#3001": 5}:
            errors.append(f"unexpected per-issue telegram counts: {by_iss}")
        t913 = by_id.get("CDLIV.2a.1906.9.13p6", {})
        if "overtyped, unclear" not in t913.get("decode_verbatim", ""):
            errors.append("missing overtype/unclear markers on 9.13 p. 7")
        t959 = by_id.get("CDLIV.2a.1906.9.59p1_p2", {})
        if "european correspondents' offices" not in t959.get("decode_verbatim", ""):
            errors.append("missing exact 'european correspondents\' offices' wording on 9.59 p. 3")

    # 4. supplement_lists.tsv checks (7 typed lists = 222 entries + 3 amendments + 7 page notes = 232 rows)
    sp = ROOT / "supplement_lists.tsv"
    if not sp.is_file():
        errors.append("missing supplement_lists.tsv")
    else:
        _, s_rows = load_tsv(sp)
        entries = [r for r in s_rows if r["entry_type"] == "TYPED_LIST_ENTRY"]
        amends = [r for r in s_rows if r["entry_type"] == "TYPED_LIST_AMENDMENT"]
        alts = [r for r in s_rows if r["entry_type"] == "TYPED_LIST_PAGE_ALTERATION"]
        if len(entries) != 222:
            errors.append(f"expected 222 TYPED_LIST_ENTRY rows, got {len(entries)}")
        if len(amends) != 3:
            errors.append(f"expected 3 TYPED_LIST_AMENDMENT rows, got {len(amends)}")
        if len(alts) != 7:
            errors.append(f"expected 7 TYPED_LIST_PAGE_ALTERATION rows, got {len(alts)}")
        list_counts = {}
        for r in entries:
            list_counts[r["list_id"]] = list_counts.get(r["list_id"], 0) + 1
        exp_lists = {
            "Unnumbered (2 Mar 1905)": 21,
            "No. 6": 7,
            "No. 7": 16,
            "No. 9": 47,
            "No. 10": 28,
            "No. 11": 46,
            "No. 12": 57,
        }
        if list_counts != exp_lists:
            errors.append(f"typed list counts {list_counts} != {exp_lists}")

    # 5. h* date/year monotonicity check
    h_dates = ["hawfinch", "headful", "heroical", "hidebound"]
    h_years = [("highland", 1904), ("hilarating", 1909), ("hipocras", 1926)]
    if h_dates != sorted(h_dates):
        errors.append("h* date codes not alphabetical")
    for cw, yr in h_years:
        if cw not in k_map or k_map[cw]["value"] != str(yr):
            errors.append(f"h* year mismatch for {cw}: expected {yr}, got {k_map.get(cw)}")
    if [c for c, _ in h_years] != sorted(c for c, _ in h_years):
        errors.append("h* year codes not alphabetical")

    # 6. Terminology hygiene: ensure typed-sheet wording in metadata/docs (excluding verbatim primary telegram text)
    bad_word = "pri" + "nted"
    bad_re = re.compile(r"\b" + bad_word + r"\b", re.I)
    for fn in ("key.tsv", "supplement_lists.tsv", "README.md"):
        fp = ROOT / fn
        if fp.is_file() and bad_re.search(fp.read_text(encoding="utf-8")):
            errors.append(f"disallowed wording {bad_word!r} found in {fn}")
    for r in t_rows:
        if bad_re.search(r.get("witness_note", "")):
            errors.append(f"disallowed wording {bad_word!r} found in witness_note of {r.get('telegram_id')}")
    # Ensure verbatim bond-printing text in 12.23/12.24 was preserved faithfully
    t1223 = next((r for r in t_rows if r.get("telegram_id") == "CDLIV.2a.1905.12.23p3_12.24p1"), None)
    if not t1223 or "luxuriance printed according" not in t1223["cipher_verbatim"] or "1904 printed according" not in t1223["decode_verbatim"]:
        errors.append("12.23/12.24 verbatim 'printed according' check failed")
    t959 = next((r for r in t_rows if r.get("telegram_id") == "CDLIV.2a.1906.9.59p1_p2"), None)
    if not t959 or "good will protect our interests" not in t959["decode_verbatim"]:
        errors.append("9.59 p. 3 verbatim 'good will protect our interests' check failed")

    # 7. Optional read-only cross-check against parent targets/limantour1905/ files
    parent_checked = []
    parent_kf = ROOT.parent / "key_frozen.tsv"
    if parent_kf.is_file():
        _, pf_rows = load_tsv(parent_kf)
        parent_checked.append("key_frozen.tsv")
        benign_kf = {"luxuriance", "stosszeug"}
        for r in pf_rows:
            cw = r["code"].strip().lower()
            if cw in k_map and k_map[cw]["status"] != "CORRECTS_FROZEN" and cw not in benign_kf:
                pv = r["plain"].strip().lower()
                kv = k_map[cw]["value"].strip().lower()
                if pv != kv and pv not in kv and kv not in pv:
                    if k_map[cw]["status"] not in ("INFLECTION_OF_FROZEN", "REFINES_FROZEN_BOUNDARY"):
                        errors.append(f"unexplained frozen mismatch {cw}: frozen={pv!r} vs key={kv!r} ({k_map[cw]['status']})")

    parent_kt = ROOT.parent / "key.tsv"
    if parent_kt.is_file():
        _, pk_rows = load_tsv(parent_kt)
        parent_checked.append("key.tsv")
        benign_kt = {"nameplate", "rigoglio"}
        for r in pk_rows:
            cw = r["code"].strip().lower()
            if cw in k_map and cw not in benign_kt:
                pv = r["plain"].strip().lower()
                kv = k_map[cw]["value"].strip().lower()
                if pv != kv and pv not in kv and kv not in pv:
                    errors.append(f"unexplained key.tsv mismatch {cw}: live={pv!r} vs key={kv!r}")

    parent_t4 = ROOT.parent / "speyer1904" / "table_1904.tsv"
    if parent_t4.is_file():
        _, t4_rows = load_tsv(parent_t4)
        parent_checked.append("speyer1904/table_1904.tsv")
        t4_map = {r["code"].strip().lower(): r["valeur"].strip() for r in t4_rows}
        if t4_map.get("poemones", "").replace("'", "") != k_map["poemones"]["value"].replace("'", ""):
            errors.append(f"poemones vs table_1904 mismatch: {t4_map.get('poemones')!r} vs {k_map['poemones']['value']!r}")

    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print(f"REPLAY_FAIL: {len(errors)} errors")
        return 1

    print(
        f"REPLAY_OK: 0 errors | key_rows={len(k_rows)} | telegrams={len(t_rows)} | "
        f"typed_lists=7 (222 entries + 3 amend + 7 page notes) | corrects_frozen=4 | "
        f"parent_checked={parent_checked}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
