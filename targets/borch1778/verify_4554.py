#!/usr/bin/env python3
"""Standalone zero-dependency verifier for borch1778 (Catalogue #4554) post-#1505 bundle."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = {
    "key_v1.tsv": "8156c183baab2fa011e4fbf83df8bd80b3218a23ab2e35e5e89dcc9509a64a21",
    "key_v2.tsv": "78c27ad392879a0a5df2809fc3f152e4ebcec616760e300bda87c817ba571bef",
    "verification/RESULT_v1.json": "6886d9d92718ebbd65b5ecb153358e3a64be251f81fd5d04bfd7c26db4199ad0",
    "verification/RESULT_v2.json": "5742ec3d1e87e346613804686b3389075418e9e08dab1bb3289a524e4834fbdc",
}


def sha256_lf(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def main() -> int:
    for ln in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        expected, rel = ln.split("  ", 1)
        p = HERE / rel
        assert p.is_file(), f"Missing {rel}"
        assert sha256_lf(p) == expected, f"SHA-256 mismatch for {rel}"

    for rel, exp in FROZEN.items():
        assert sha256_lf(HERE / rel) == exp, f"Frozen file modified: {rel}"

    assert (HERE / "wrapper_p589.txt").is_file(), "Missing wrapper_p589.txt"
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["target"] == "borch1778"
    assert prof["documents"][0]["transcription"]["by"] == "llm from images"

    for p in HERE.rglob("*"):
        if p.is_file():
            assert p.suffix.lower() not in (".png", ".jpg", ".jpeg", ".pdf", ".tif", ".tiff"), f"Forbidden binary: {p}"
            if p.suffix.lower() in (".md", ".txt", ".tsv", ".json", ".py", ".sha256"):
                raw = p.read_bytes()
                assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM in {p}"
                assert b"\r" not in raw, f"CR in {p}"

    print("verify_4554.py: ALL CHECKS PASSED (post-#1505 + wrapper_p589.txt + frozen v1/v2=OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
