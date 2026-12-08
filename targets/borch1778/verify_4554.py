#!/usr/bin/env python3
"""Standalone zero-dependency verifier for borch1778 (Catalogue #4554) submission bundle."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN_V1 = {
    "key_v1.tsv": "8156c183baab2fa011e4fbf83df8bd80b3218a23ab2e35e5e89dcc9509a64a21",
    "transcription_v1.txt": "8bf5bb9006b77ae6501e711c5228dcadc14f89734ee2a529f76afb4d055b1331",
    "verification/RESULT_v1.json": "6886d9d92718ebbd65b5ecb153358e3a64be251f81fd5d04bfd7c26db4199ad0",
}


def sha256_lf(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def count_cipher_tokens(path: Path) -> int:
    n = 0
    for ln in path.read_text(encoding="utf-8").splitlines():
        if re.match(r"^p58[5678]_L\d+\t", ln):
            toks = re.sub(r"\{[^}]+\}", " ", ln.split("\t", 1)[1]).replace("—", " ").replace("[del]", " ").replace("/", " ")
            n += len(toks.split())
    return n


def main() -> int:
    # 1. Verify SHA256SUMS.txt
    for ln in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        expected, rel = ln.split("  ", 1)
        p = HERE / rel
        assert p.is_file(), f"Missing {rel}"
        got = sha256_lf(p)
        assert got == expected, f"SHA-256 mismatch for {rel}: {got} != {expected}"

    # 2. Verify frozen v1 preservation
    for rel, exp in FROZEN_V1.items():
        assert sha256_lf(HERE / rel) == exp, f"Frozen v1 file modified: {rel}"

    # 3. Verify 886==886 token parity between v1 and v2
    n1 = count_cipher_tokens(HERE / "transcription_v1.txt")
    n2 = count_cipher_tokens(HERE / "transcription_v2.txt")
    assert n1 == 886 and n2 == 886, f"Token parity failed: v1={n1}, v2={n2}"

    # 4. Verify zero-silent-emendation hole parity (reading.md == profile.json == word_audit.tsv)
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["target"] == "borch1778"
    assert prof["documents"][0]["transcription"]["by"] == "llm from images"
    assert len(prof["outcome"]["parts"]) == 2
    reading_holes = len(re.findall(r"\[\?[^\]]+\]", (HERE / "reading.md").read_text(encoding="utf-8")))
    audit_open = sum(int(l.split("\t")[5]) for l in (HERE / "word_audit.tsv").read_text(encoding="utf-8").splitlines()[1:])
    prof_holes = prof["outcome"]["texts"][0]["holes"]
    assert reading_holes == audit_open == prof_holes, f"Hole parity failed: reading={reading_holes}, audit={audit_open}, profile={prof_holes}"

    # 5. Verify zero images/PDFs and pure UTF-8/LF
    for p in HERE.rglob("*"):
        if p.is_file():
            assert p.suffix.lower() not in (".png", ".jpg", ".jpeg", ".pdf", ".tif", ".tiff"), f"Forbidden binary: {p}"
            if p.suffix.lower() in (".md", ".txt", ".tsv", ".json", ".py", ".sha256"):
                raw = p.read_bytes()
                assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM in {p}"
                assert b"\r" not in raw, f"CR in {p}"

    print(f"verify_4554.py: ALL CHECKS PASSED (tokens={n2}, holes={reading_holes}, frozen_v1=OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
