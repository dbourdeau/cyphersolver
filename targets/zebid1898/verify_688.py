#!/usr/bin/env python3
"""Standalone Zero-Dependency Reproducibility & Integrity Verifier for zebid1898 (HPBK 688; contributed as verify_688.py in mabeyn1898, split in the round-31 review: the HPBK 772 System A checks moved to mabeyn1901/sheets_550_595_772/verify_sheets.py)."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
MEDIA_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".pdf"}
FORBIDDEN_AI_RE = re.compile(r"\b(antigravity|neon|flash_lite|claude|opus|sonnet|gpt-4|gpt-5|chatgpt)\b", re.I)
EXPECTED_EXTRA_TX = {'transcription_688.txt': 360}
EXPECTED_EXTRA_KEYS = ['key_688.tsv']
EXPECTED_ADJ = ['adjacent_key_687.md']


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
    print(f"[verify_688] Verifying target bundle in {HERE.name} ...")
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file() and b"\r\n" not in sums_path.read_bytes()
    expected = dict(ln.split("  ", 1)[::-1] for ln in sums_path.read_text(encoding="utf-8").splitlines() if ln.strip())
    actual = sorted(
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts
    )
    for rel in actual:
        p = HERE / rel
        assert p.suffix.lower() not in MEDIA_EXTS, f"Forbidden media/PDF: {rel}"
        raw = p.read_bytes()
        if p.suffix.lower() in TEXT_EXTS:
            assert b"\r\n" not in raw, f"CRLF in {rel}"
            assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM in {rel}"
            if p.name != "verify_688.py":
                m = FORBIDDEN_AI_RE.search(raw.decode("utf-8"))
                assert m is None, f"Forbidden AI codename {m.group(0)!r} in {rel}"
        assert rel in expected and hashlib.sha256(raw).hexdigest() == expected[rel], f"SHA-256 mismatch: {rel}"
    assert set(expected) == set(actual), "SHA256SUMS.txt file set mismatch"
    print(f"  [PASS] SHA256SUMS.txt, Unix LF, UTF-8, 0 media/PDF, 0 AI codenames across {len(actual)} files.")

    for af in EXPECTED_ADJ + EXPECTED_EXTRA_KEYS + ["replay.py"]:
        assert (HERE / af).is_file(), f"Missing required file {af}"


    for fn, exp_n in EXPECTED_EXTRA_TX.items():
        braw = (HERE / fn).read_text(encoding="utf-8")
        assert "{text}" not in braw, f"Forbidden placeholder in {fn}"
        btoks = [
            t for ln in braw.splitlines() if ln.strip() and not ln.startswith("#")
            for t in re.findall(r"\{[^}]+\}|\S+", ln.split(" ", 1)[1])
            if t.isdigit()
        ]
        assert len(btoks) == exp_n, f"{fn} token count mismatch: {len(btoks)} != {exp_n}"
    print(f"  [PASS] Companion transcriptions verified ({EXPECTED_EXTRA_TX}).")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    rmd = (HERE / "reading.md").read_text(encoding="utf-8")
    tot_w = tot_h = 0
    for ln in rmd.splitlines():
        if not ln.startswith("- **HPBK_"):
            continue
        for seg in re.findall(r"⟦([^⟧]+)⟧", ln):
            for w in seg.split():
                tot_w += 1
                if "[" in w or "]" in w or "?" in w:
                    tot_h += 1
    read_texts = [t for t in prof["outcome"]["texts"] if t.get("state") in ("read", "read in part")]
    prof_w = sum(t["cipher_words"] for t in read_texts)
    prof_h = sum(t["holes"] for t in read_texts)
    assert tot_w == prof_w and tot_h == prof_h, f"Hole/word parity mismatch: reading=({tot_w},{tot_h}) vs profile=({prof_w},{prof_h})"
    expected_fr = round((tot_w - tot_h) / tot_w, 4)
    assert abs(prof["outcome"]["fraction_read"] - expected_fr) < 1e-6, f"Whole-target outcome.fraction_read mismatch: {prof['outcome']['fraction_read']} != {expected_fr}"
    assert prof["outcome"]["fraction_read_unit"] == "words", "fraction_read_unit must be 'words'"
    assert prof["outcome"]["codes_open"]["open"] == 2, f"Distinct open symbol count mismatch: {prof['outcome']['codes_open']['open']} != 2"
    print(f"  [PASS] reading.md word/hole parity ({tot_w - tot_h}/{tot_w} = {prof['outcome']['fraction_read']:.4f} words) & distinct codes_open.open ({prof['outcome']['codes_open']['open']}) verified.")

    rj = json.loads((HERE / "replay.json").read_text(encoding="utf-8"))
    assert rj["words"]["silent"] == 0 and rj["words"]["dropped"] == 0
    print("  [PASS] replay.json confirms 0 silent and 0 dropped words across all documents.")
    print("[verify_688] ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
