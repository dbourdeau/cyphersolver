#!/usr/bin/env python3
"""Standalone zero-dependency verifier for borch1778b (Catalogue #4555) submission bundle (post-#1505)."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha256_lf(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def main() -> int:
    for ln in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        expected, rel = ln.split("  ", 1)
        p = HERE / rel
        assert p.is_file(), f"Missing {rel}"
        got = sha256_lf(p)
        assert got == expected, f"SHA-256 mismatch for {rel}: {got} != {expected}"

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["target"] == "borch1778b"
    assert prof["documents"][0]["transcription"]["by"] == "llm from images"
    assert "human_check" not in prof["outcome"]

    reading_txt = (HERE / "reading.md").read_text(encoding="utf-8")
    cipher_spans = "".join(re.findall(r"⟦[^⟧]+⟧", reading_txt))
    open_code_holes = len(re.findall(r"\[\?[^\]]+\]", cipher_spans))
    supplied_holes = len(re.findall(r"\[(?!\?)[^\]]+\]", cipher_spans))
    audit_open = sum(int(l.split("\t")[5]) for l in (HERE / "word_audit.tsv").read_text(encoding="utf-8").splitlines()[1:])
    prof_open = prof["outcome"]["codes_open"]["tokens_open"]
    prof_total_holes = prof["outcome"]["texts"][0]["holes"]
    assert open_code_holes == audit_open == prof_open, f"Open-code parity failed: reading={open_code_holes}, audit={audit_open}, profile={prof_open}"
    assert open_code_holes + supplied_holes == prof_total_holes, f"Total-hole parity failed: {open_code_holes}+{supplied_holes} != {prof_total_holes}"

    for p in HERE.rglob("*"):
        if p.is_file():
            assert p.suffix.lower() not in (".png", ".jpg", ".jpeg", ".pdf", ".tif", ".tiff"), f"Forbidden binary: {p}"
            if p.suffix.lower() in (".md", ".txt", ".tsv", ".json", ".py", ".sha256"):
                raw = p.read_bytes()
                assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM in {p}"
                assert b"\r" not in raw, f"CR in {p}"

    print(f"verify_4555.py: ALL CHECKS PASSED (open_codes={open_code_holes}, supplied={supplied_holes}, total_holes={prof_total_holes}, files_verified=OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
