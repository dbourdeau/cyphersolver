#!/usr/bin/env python3
"""Standalone Zero-Dependency Integrity & Reproducibility Verifier for Catalogue No. 4165 (`mauborgne1919`)."""
from __future__ import annotations

import collections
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


def main() -> int:
    print(f"[verify_4165] Verifying target bundle in {HERE.name} ...")
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    raw_sums = sums_path.read_bytes()
    assert b"\r\n" not in raw_sums, "CRLF in SHA256SUMS.txt"
    assert not raw_sums.startswith(b"\xef\xbb\xbf"), "UTF-8 BOM in SHA256SUMS.txt"

    expected = {}
    for ln in sums_path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            h, rel = ln.split("  ", 1)
            assert rel not in LIVING and rel != "SHA256SUMS.txt", f"Living/hash file must be excluded from SHA256SUMS.txt: {rel}"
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
            if p.name != "verify_4165.py":
                low = raw.decode("utf-8").lower()
                for bad in FORBIDDEN_CODENAMES:
                    assert not re.search(r"\b" + re.escape(bad) + r"\b", low), f"Forbidden codename {bad!r} in {rel}"
        if rel in LIVING:
            continue
        assert rel in expected, f"Unlisted file: {rel}"
        assert hashlib.sha256(raw).hexdigest() == expected[rel], f"SHA-256 mismatch: {rel}"
    assert not (set(expected) - set(actual)), f"Missing files: {sorted(set(expected) - set(actual))}"
    print(f"  [PASS] SHA256SUMS.txt, Unix LF, no BOM, 0 media, 0 codenames across {len(actual)} files.")

    # Deterministic transcription.txt -> cipher_symbols.txt check
    t_lines = [ln.strip() for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
               if ln.strip() and not ln.startswith("#") and not (ln.startswith("{") and ln.endswith("}"))]
    assert len(t_lines) == 20, f"Expected 20 cipher lines, got {len(t_lines)}"
    derived = "# Deterministically derived single-symbol stream from transcription.txt (20 lines, 867 symbols)\n" + "\n".join(
        " ".join(ch for ch in ln if ch != " ") for ln in t_lines
    ) + "\n"
    assert (HERE / "cipher_symbols.txt").read_text(encoding="utf-8") == derived, "cipher_symbols.txt mismatch"
    syms = [ch for ln in t_lines for ch in ln if ch != " "]
    assert len(syms) == 867 and len(set(syms)) == 32, f"Unexpected counts: {len(syms)}/{len(set(syms))}"

    # SIGN-MAP.tsv frequency check
    counts = collections.Counter(syms)
    sm_rows = [ln.split("\t") for ln in (HERE / "SIGN-MAP.tsv").read_text(encoding="utf-8").splitlines()[1:] if ln.strip()]
    assert len(sm_rows) == 32 and sum(int(r[1]) for r in sm_rows) == 867
    for r in sm_rows:
        assert counts[r[0]] == int(r[1]), f"SIGN-MAP count mismatch for {r[0]}"

    # profile.json consistency check
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["schema_version"] == 1 and prof["target"] == "mauborgne1919"
    assert prof["documents"][0]["length"]["tokens"] == 867 and prof["documents"][0]["length"]["distinct"] == 32

    # frames.tsv clean-URL check (no third-party mirror URLs)
    frames_txt = (HERE / "frames.tsv").read_text(encoding="utf-8")
    assert "files.4in1.ws" not in frames_txt, "Third-party mirror URL found in frames.tsv"

    # Portability & execution check on baudot_diagnostics.py
    bd_txt = (HERE / "baudot_diagnostics.py").read_text(encoding="utf-8")
    assert "C:\\" not in bd_txt and "c:\\" not in bd_txt, "Hardcoded Windows path in baudot_diagnostics.py"
    r = subprocess.run([sys.executable, "-B", str(HERE / "baudot_diagnostics.py")], capture_output=True, text=True)
    assert r.returncode == 0, f"baudot_diagnostics.py failed: {r.stderr}"
    print("  [PASS] Transcription, cipher_symbols.txt (867/32), SIGN-MAP.tsv, profile.json, and baudot_diagnostics.py verified.")
    print("ALL CHECKS PASSED (rc = 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
