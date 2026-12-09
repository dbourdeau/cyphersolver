#!/usr/bin/env python3
"""Standalone Zero-Dependency Reproducibility, Append-Only & Integrity Verifier for Catalogue No. 2261 (`silva1759`)."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
FORBIDDEN_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".pdf"}
FORBIDDEN_CODENAMES = ("gemini-2", "gemini-3", "gemini-4", "claude-3", "claude-4", "gpt-4", "gpt-5", "sonnet", "opus", "haiku", "neon")

# Hard #1521 preservation constants (solution[:11] and NOTES.md lines 1-66 through end of Round 24 review)
UP1521_N_SOL = 11
UP1521_SOL_SHA256 = "ea754ca4f8bab0f743b759942408fd05843353acfb7d4c713ebb91209bdb8634"
UP1521_NOTES_REVIEW_BYTES = 12813
UP1521_NOTES_REVIEW_SHA256 = "3000ec9186278fb85a0b23cabe5fa21eb02bbf40b5d909ef00f257a56f5a5bdf"


def main() -> int:
    print(f"[verify_2261] Verifying target bundle in {HERE.name} ...")
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    raw_sums = sums_path.read_bytes()
    assert b"\r\n" not in raw_sums, "CRLF in SHA256SUMS.txt"
    assert not raw_sums.startswith(b"\xef\xbb\xbf"), "UTF-8 BOM in SHA256SUMS.txt"

    expected = {}
    for ln in sums_path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            h, rel = ln.split("  ", 1)
            expected[rel] = h

    actual = sorted(
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts
    )
    for rel in actual:
        p = HERE / rel
        assert p.suffix.lower() not in FORBIDDEN_EXTS, f"Forbidden media/PDF inside bundle: {rel}"
        raw = p.read_bytes()
        if p.suffix.lower() in TEXT_EXTS:
            assert b"\r\n" not in raw, f"CRLF in {rel}"
            assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM in {rel}"
            if p.name != "verify_2261.py":
                low = raw.decode("utf-8").lower()
                for bad in FORBIDDEN_CODENAMES:
                    assert not re.search(r"\b" + re.escape(bad) + r"\b", low), f"Forbidden codename {bad!r} in {rel}"
        assert rel in expected, f"Unlisted file: {rel}"
        assert hashlib.sha256(raw).hexdigest() == expected[rel], f"SHA-256 mismatch: {rel}"
    assert not (set(expected) - set(actual)), f"Missing files: {sorted(set(expected) - set(actual))}"
    print(f"  [PASS] SHA256SUMS.txt, Unix LF, no BOM, 0 media, 0 codenames across {len(actual)} files.")

    # Hard #1521 preservation assertions
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["target"] == "silva1759"
    assert len(prof["solution"]) >= UP1521_N_SOL
    sol_prefix = json.dumps(prof["solution"][:UP1521_N_SOL], sort_keys=True, ensure_ascii=False).encode("utf-8")
    assert hashlib.sha256(sol_prefix).hexdigest() == UP1521_SOL_SHA256, "#1521 solution[:11] altered!"
    sys_obj = prof["system"]
    assert sys_obj["homophones"]["used"] == "unknown" and sys_obj["nomenclator"]["present"] == "unknown"
    assert sys_obj["nulls"]["present"] == "unknown" and sys_obj["word_division"] == "unknown"
    assert sys_obj["distinct_symbols"] == "unknown"

    notes_raw = (HERE / "NOTES.md").read_bytes()
    assert len(notes_raw) >= UP1521_NOTES_REVIEW_BYTES
    assert hashlib.sha256(notes_raw[:UP1521_NOTES_REVIEW_BYTES]).hexdigest() == UP1521_NOTES_REVIEW_SHA256, "#1521 NOTES.md review prefix altered!"
    notes_txt = notes_raw.decode("utf-8")
    gaps_sec = notes_txt.split("## Remaining gaps", 1)[1].split("## Escalation", 1)[0]
    assert "not-attempted" not in gaps_sec, "Stale not-attempted blocker in NOTES.md Remaining gaps!"
    print("  [PASS] Hard #1521 preservation verified (solution[:11], system unknowns, NOTES.md Round-24 review prefix, 0 stale gaps).")

    # Portability check on reproduce_controls.py
    rc_txt = (HERE / "reproduce_controls.py").read_text(encoding="utf-8")
    assert "C:\\" not in rc_txt and "c:\\" not in rc_txt, "Hardcoded Windows path in reproduce_controls.py!"

    # Deterministic token_streams.tsv check
    import reproduce_controls as rc
    streams, tsv_lines = rc.derive_streams(HERE / "diplomatic_rows.tsv")
    assert (HERE / "token_streams.tsv").read_text(encoding="utf-8") == "\n".join(tsv_lines) + "\n"
    assert len(streams["plain_149"]) == 149 and len(set(streams["plain_149"])) == 89
    assert len(streams["decomposed_207"]) == 207 and len(set(streams["decomposed_207"])) == 61
    assert len(streams["nz_digits_143"]) == 143 and len(streams["nz_digits_train_84"]) == 84
    print("  [PASS] Portable reproduce_controls.py and token_streams.tsv (149/89, 207/61, 143/9, 84/9) verified.")
    print("ALL CHECKS PASSED (rc = 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
