#!/usr/bin/env python3
"""Standalone Zero-Dependency Integrity & Reproducibility Verifier for Catalogue No. 2028 (`sophie1644`)."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
FORBIDDEN_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".pdf"}
FORBIDDEN_CODENAMES = ("gemini-2", "gemini-3", "gemini-4", "claude-3", "claude-4", "gpt-4", "gpt-5", "sonnet", "opus", "haiku", "neon")
LIVING = {"NOTES.md", "profile.json"}


def main() -> int:
    print(f"[verify_2028] Verifying target bundle in {HERE.name} ...")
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
            if p.name != "verify_2028.py":
                txt = raw.decode("utf-8")
                low = txt.lower()
                for bad in FORBIDDEN_CODENAMES:
                    assert not re.search(r"\b" + re.escape(bad) + r"\b", low), f"Forbidden codename {bad!r} in {rel}"
                if p.name in ("NOTES.md", "reading.md", "translation.md"):
                    assert "\u2014" not in txt and "\u2013" not in txt, f"Unicode em/en-dash found in {rel}"
        if rel in LIVING:
            assert rel not in expected, f"Living file {rel} must not be hashed in SHA256SUMS.txt"
            continue
        assert rel in expected, f"Unlisted file: {rel}"
        assert hashlib.sha256(raw).hexdigest() == expected[rel], f"SHA-256 mismatch: {rel}"
    assert not (set(expected) - set(actual)), f"Missing files: {sorted(set(expected) - set(actual))}"
    print(f"  [PASS] SHA256SUMS.txt, Unix LF, no BOM, 0 media, 0 codenames across {len(actual)} files.")

    # Cross-check profile.json against cipher_tokens.txt and SIGN-MAP.tsv
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["target"] == "sophie1644"
    lines = [l for l in (HERE / "cipher_tokens.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.lstrip().startswith(("#", "=="))]
    toks = [t.strip(".,;:") or t for t in "\n".join(lines).split()]
    doc_len = prof["documents"][0]["length"]
    assert doc_len["tokens"] == len(toks), f"Token count mismatch: {doc_len['tokens']} vs {len(toks)}"
    assert doc_len["distinct"] == len(set(toks)), f"Distinct count mismatch: {doc_len['distinct']} vs {len(set(toks))}"

    sm_rows = list(csv.DictReader((HERE / "SIGN-MAP.tsv").open(encoding="utf-8"), delimiter="\t"))
    sym_toks = [t for t in toks if re.fullmatch(r"SYM_\d{2}", t)]
    assert sum(int(r["count"]) for r in sm_rows) == len(sym_toks), "SIGN-MAP.tsv sum mismatch with cipher_tokens.txt"
    print(f"  [PASS] profile.json ({len(toks)} tokens, {len(set(toks))} distinct) and SIGN-MAP.tsv ({len(sm_rows)} types, {len(sym_toks)} graphic tokens) verified.")
    print("ALL CHECKS PASSED (rc = 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
