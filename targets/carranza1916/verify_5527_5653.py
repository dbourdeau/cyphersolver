#!/usr/bin/env python3
"""Standalone verifier for carranza1916 (#5527 + #5653).
Runs in-place, after clean-room unzip, or on Windows CRLF checkouts (normalizes \r\n -> \n on read/hash)."""
from __future__ import annotations

import hashlib
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TEXT_EXTS = {".py", ".json", ".md", ".txt", ".tsv", ".sha256"}


def read_text_lf(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def sha256_norm(path: pathlib.Path) -> str:
    raw = path.read_bytes()
    if path.suffix.lower() in TEXT_EXTS:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    # 1. Verify SHA256SUMS.txt (must exclude NOTES.md, profile.json, SHA256SUMS.txt)
    sums_path = HERE / "SHA256SUMS.txt"
    checked = 0
    for ln in read_text_lf(sums_path).splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        digest, rel = ln.split("  ", 1)
        assert rel not in {"NOTES.md", "profile.json", "SHA256SUMS.txt"}, f"Forbidden in SHA256SUMS: {rel}"
        p = HERE / rel
        assert p.exists(), f"Missing file: {rel}"
        got = sha256_norm(p)
        assert got == digest, f"SHA-256 mismatch on {rel}: expected {digest}, got {got}"
        checked += 1

    # 2. Verify frames.tsv (9 columns, 5 rows, zero blank cells)
    flines = read_text_lf(HERE / "frames.tsv").splitlines()
    assert len(flines) == 6, f"Expected header + 5 frame rows, got {len(flines)}"
    for row in flines:
        cols = row.split("\t")
        assert len(cols) == 9 and all(c.strip() for c in cols), f"Bad frames.tsv row: {row}"

    # 3. Verify key_v1.tsv matches verification/key_v1.tsv (CRLF-normalized)
    assert read_text_lf(HERE / "key_v1.tsv") == read_text_lf(HERE / "verification" / "key_v1.tsv")

    # 4. Verify RESULT_v1.json
    res = json.loads(read_text_lf(HERE / "verification" / "RESULT_v1.json"))
    assert res["verdict"] == "VALIDATED" and res["score"] >= 0.70

    # 5. Verify zero Unicode em/en-dashes in text files (CRLF tolerated on Windows checkouts)
    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix.lower() in {".py", ".json", ".md", ".txt", ".tsv"}:
            txt = read_text_lf(p)
            assert "\u2014" not in txt and "\u2013" not in txt, f"Unicode dash found in {p.name}"

    print(f"verify_5527_5653.py PASS: {checked} SHA-256 entries, 5 frames, RESULT_v1={res['verdict']} (lex={res['score']}, z={res['z']}, p={res['p_empirical']}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
