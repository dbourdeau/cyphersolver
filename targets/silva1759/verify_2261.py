#!/usr/bin/env python3
"""Standalone Zero-Dependency Reproducibility & Integrity Verifier for Catalogue No. 2261 (`silva1759`)."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
FORBIDDEN_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".pdf"}
FORBIDDEN_CODENAMES = ("gemini-2", "gemini-3", "gemini-4", "claude-3", "claude-4", "gpt-4", "gpt-5", "sonnet", "opus", "haiku", "neon")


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

    # Verify profile.json, frames.tsv, diplomatic_rows.tsv, transcription_v1.txt
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["target"] == "silva1759"
    assert prof["documents"][0]["length"]["file"] == "transcription_v1.txt"
    assert prof["documents"][0]["transcription"]["by"] == "llm from images"

    frames = [ln for ln in (HERE / "frames.tsv").read_text(encoding="utf-8").splitlines()[1:] if ln.strip()]
    assert len(frames) == 6, f"Expected 6 frames, got {len(frames)}"

    rows = [ln.split("\t") for ln in (HERE / "diplomatic_rows.tsv").read_text(encoding="utf-8").splitlines()[1:] if ln.strip()]
    sections = {r[1] for r in rows}
    expected_secs = {"Maim", "Maim Reverso", "Goa", "Lx.a", "Franca", "Hispanha", "Inglaterra"}
    assert sections == expected_secs, f"Section mismatch: {sections} != {expected_secs}"
    main_29 = [r for r in rows if r[7] != "none"]
    assert len(main_29) == 29, f"Expected 29 main lines, got {len(main_29)}"

    tx = (HERE / "transcription_v1.txt").read_text(encoding="utf-8")
    for sec_hdr in ("SECTION 1: Maim", "SECTION 2: Maim Reverso", "SECTION 3: Goa", "SECTION 4: Lx.a", "SECTION 5: Franca", "SECTION 6: Hispanha", "SECTION 7: Inglaterra"):
        assert sec_hdr in tx, f"Missing {sec_hdr} in transcription_v1.txt"

    print(f"  [PASS] profile.json, frames.tsv (6 scans), diplomatic_rows.tsv (7 sections, 29 main lines), transcription_v1.txt verified.")
    print("ALL CHECKS PASSED (rc = 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
