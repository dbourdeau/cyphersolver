#!/usr/bin/env python3
"""Standalone Zero-Dependency Integrity & Reproducibility Verifier for Catalogue #4663 (`thun1904`).

Usage:
  python verify_4663.py              # CRLF-safe verification (passes on LF and Windows CRLF checkouts)
  python verify_4663.py --strict-lf  # also enforce strict Unix LF on all text files
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
FORBIDDEN_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".pdf"}
FORBIDDEN_CODENAMES = ("gemini-2", "gemini-3", "gemini-4", "claude-3", "claude-4", "gpt-4", "gpt-5", "sonnet", "opus", "haiku", "neon")
LIVING = {"NOTES.md", "profile.json"}


def norm_hash(path: Path) -> str:
    raw = path.read_bytes()
    if path.suffix.lower() in TEXT_EXTS:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict-lf", action="store_true", help="Fail if any text file contains CRLF")
    args = ap.parse_args()

    print(f"[verify_4663] Verifying target bundle in {HERE.name} (strict_lf={args.strict_lf}) ...")
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    assert (HERE / "sibling_1915.txt").is_file(), "Missing sibling_1915.txt"
    raw_sums = sums_path.read_bytes()
    assert not raw_sums.startswith(b"\xef\xbb\xbf"), "UTF-8 BOM in SHA256SUMS.txt"
    if args.strict_lf:
        assert b"\r\n" not in raw_sums, "CRLF in SHA256SUMS.txt"

    expected: dict[str, str] = {}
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
            assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM in {rel}"
            if args.strict_lf:
                assert b"\r\n" not in raw, f"CRLF in {rel}"
            txt = raw.decode("utf-8")
            if p.name != "verify_4663.py":
                assert "C:\\" not in txt and "c:\\" not in txt and "/Users/" not in txt, f"Local path in {rel}"
                low = txt.lower()
                for bad in FORBIDDEN_CODENAMES:
                    assert not re.search(r"\b" + re.escape(bad) + r"\b", low), f"Forbidden codename {bad!r} in {rel}"
        if rel in LIVING:
            continue
        assert rel in expected, f"Unlisted file: {rel}"
        assert norm_hash(p) == expected[rel], f"SHA-256 mismatch: {rel}"

    missing = sorted(set(expected) - set(actual))
    assert not missing, f"Missing files: {missing}"
    print(f"  [PASS] SHA256SUMS.txt, no BOM, 0 media, 0 local paths, 0 codenames across {len(actual)} files.")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["target"] == "thun1904", f"Unexpected target: {prof.get('target')}"
    assert prof["documents"][0]["length"]["tokens"] == 52
    assert prof["documents"][0]["length"]["distinct"] == 41
    print("  [PASS] profile.json target and measured token counts (52 / 41) verified.")

    rc = subprocess.run([sys.executable, str(HERE / "reproduce_controls.py"), "--verify"], capture_output=True, text=True, encoding="utf-8")
    assert rc.returncode == 0, f"reproduce_controls.py --verify failed: {rc.stderr}"
    print(f"  [PASS] {rc.stdout.strip()}")
    print("ALL CHECKS PASSED (rc = 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
