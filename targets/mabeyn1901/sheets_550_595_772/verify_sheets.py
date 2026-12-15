#!/usr/bin/env python3
"""Verifier for the System A sheets HPBK 550, 595 and 772 in mabeyn1901/sheets_550_595_772/.

They were filed by impossiblebearclaw in mabeyn1902 (550, 595; verify_2577.py) and mabeyn1898 (772; verify_2575.py)
and moved here in the round-31 review (one key, one folder). These are the System A checks of those two scripts,
with the paths changed: the raw diplomatic digits are shifted per sheet and decoded with ../key.tsv, the one System A
codebook, and must give decode_*.txt exactly; the reading's words and holes must match the profile entries.
File hashes are checked by ../verify_2647.py over the whole folder.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOP = HERE.parent
SHEET_SHIFTS = {"HPBK_550": ("E2", 18), "HPBK_595": ("E1", 0), "HPBK_772": ("E1", 0)}
PAIRS = {"transcription_550_595.txt": ("decode_550_595.txt", 58), "transcription_772.txt": ("decode_772.txt", 26)}
DOCS = ("hpbk-550", "hpbk-595", "hpbk-772")


def is_raw_sysa(tok: str) -> bool:
    return tok.isdigit() and 4 <= len(tok) <= 5


def shift_base9(raw: str, edition: str, delta: int) -> str:
    if len(raw) != 5 or not raw.isdigit() or "0" in raw:
        return raw
    p1, p2 = int(raw[0]) - 1, int(raw[1]) - 1
    idx = (p1 * 9 + p2 + delta) % 81
    np1, np2 = divmod(idx, 9)
    return f"{edition}_{np1 + 1}{np2 + 1}{raw[2:]}"


def main() -> int:
    print("[verify_sheets] HPBK 550, 595, 772 in mabeyn1901/sheets_550_595_772 ...")
    km = {
        ln.split("\t")[0]: (ln.split("\t")[1], ln.split("\t")[4])
        for ln in (TOP / "key.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#") and not ln.startswith("code\t")
    }
    for tfile, (dfile, n_expected) in PAIRS.items():
        tx_raw = (HERE / tfile).read_text(encoding="utf-8")
        assert "E1_" not in tx_raw and "E2_" not in tx_raw, f"Pre-shifted prefix in {tfile}"
        tx = [ln.strip() for ln in tx_raw.splitlines() if ln.strip() and not ln.startswith("#")]
        dec = [ln.strip() for ln in (HERE / dfile).read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
        assert len(tx) == len(dec), f"{tfile}/{dfile} line count"
        cg = 0
        for tl, dl in zip(tx, dec):
            lid, rest = tl.split(" ", 1)
            ed, delta = SHEET_SHIFTS["_".join(lid.split("_")[:2])]
            exp_d = []
            for t in re.findall(r"\{[^}]+\}|\S+", rest):
                if is_raw_sysa(t):
                    cg += 1
                    assert "0" not in t, f"Zero digit in {t}"
                    canon = shift_base9(t, ed, delta)
                    v, st = km.get(canon, ("?", "open"))
                    exp_d.append(v if (st == "anchored" and v != "?") else f"[?{canon}]")
                else:
                    exp_d.append(t)
            assert dl == f"{lid} " + " ".join(exp_d), f"{dfile} mismatch on {lid}"
        assert cg == n_expected, f"{tfile}: expected {n_expected} System A groups, got {cg}"
        print(f"  [PASS] {tfile} -> {dfile}: {cg} groups decode with ../key.tsv")

    prof = json.loads((TOP / "profile.json").read_text(encoding="utf-8"))
    texts = {t["doc"]: t for t in prof["outcome"]["texts"]}
    rmd = (HERE / "reading.md").read_text(encoding="utf-8")
    counts = {}
    sec = None
    for ln in rmd.splitlines():
        m = re.match(r"## HPBK (\d+)", ln)
        if m:
            sec = f"hpbk-{m.group(1)}"
            counts[sec] = [0, 0]
            continue
        if sec and ln.startswith("- **HPBK_"):
            for seg in re.findall(r"⟦([^⟧]+)⟧", ln):
                for w in seg.split():
                    counts[sec][0] += 1
                    if "[" in w or "]" in w or "?" in w:
                        counts[sec][1] += 1
    for d in DOCS:
        w, h = counts[d]
        assert texts[d]["cipher_words"] == w and texts[d]["holes"] == h, f"{d}: reading ({w},{h}) vs profile ({texts[d]['cipher_words']},{texts[d]['holes']})"
        print(f"  [PASS] {d}: {w - h}/{w} cipher words, {h} holes, as in ../profile.json")
    print("[verify_sheets] ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
