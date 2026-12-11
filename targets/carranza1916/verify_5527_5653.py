#!/usr/bin/env python3
"""Standalone verifier for carranza1916 (#5527 + #5653). Runs in-place or after clean-room unzip."""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def sha256_norm(path: pathlib.Path) -> str:
    raw = path.read_bytes()
    if path.suffix.lower() in {".py", ".json", ".md", ".txt", ".tsv", ".sha256"}:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    # 1. Verify SHA256SUMS.txt (must exclude NOTES.md, profile.json, SHA256SUMS.txt)
    sums_path = HERE / "SHA256SUMS.txt"
    checked = 0
    for ln in sums_path.read_text(encoding="utf-8").splitlines():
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
    flines = (HERE / "frames.tsv").read_text(encoding="utf-8").splitlines()
    assert len(flines) == 6, f"Expected header + 5 frame rows, got {len(flines)}"
    for row in flines:
        cols = row.split("\t")
        assert len(cols) == 9 and all(c.strip() for c in cols), f"Bad frames.tsv row: {row}"

    # 3. Verify key_v1.tsv matches verification/key_v1.tsv byte-for-byte
    assert (HERE / "key_v1.tsv").read_bytes() == (HERE / "verification" / "key_v1.tsv").read_bytes()

    # 4. Verify RESULT_v1.json
    res = json.loads((HERE / "verification" / "RESULT_v1.json").read_text(encoding="utf-8"))
    assert res["verdict"] == "VALIDATED" and res["score"] >= 0.70

    # 5. Verify zero Unicode em/en-dashes and zero CRLF in text files
    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix.lower() in {".py", ".json", ".md", ".txt", ".tsv"}:
            raw = p.read_bytes()
            assert b"\r\n" not in raw, f"CRLF found in {p.name}"
            txt = raw.decode("utf-8")
            assert "\u2014" not in txt and "\u2013" not in txt, f"Unicode dash found in {p.name}"

    print(f"verify_5527_5653.py PASS: {checked} SHA-256 entries, 5 frames, RESULT_v1={res['verdict']} (lex={res['score']}, z={res['z']}, p={res['p_empirical']}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
