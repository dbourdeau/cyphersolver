#!/usr/bin/env python3
"""Standalone Zero-Dependency Integrity & Reproducibility Verifier for Catalogue #5280 (`tuka1941`).

Usage:
  python verify_tuka1941.py              # CRLF-safe verification (passes on LF and Windows CRLF checkouts)
  python verify_tuka1941.py --strict-lf  # also enforce strict Unix LF on all text files
  python verify_tuka1941.py --regen-sums # regenerate SHA256SUMS.txt (strictly excluding NOTES.md, profile.json, SHA256SUMS.txt)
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


def list_bundle_files() -> list[str]:
    return sorted(
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts
    )


def regen_sums() -> None:
    lines = []
    for rel in list_bundle_files():
        if rel in LIVING:
            continue
        lines.append(f"{norm_hash(HERE / rel)}  {rel}")
    (HERE / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"[verify_tuka1941] Regenerated SHA256SUMS.txt ({len(lines)} files; excluded NOTES.md, profile.json, SHA256SUMS.txt).")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict-lf", action="store_true", help="Fail if any text file contains CRLF")
    ap.add_argument("--regen-sums", action="store_true", help="Regenerate SHA256SUMS.txt and exit")
    args = ap.parse_args()

    if args.regen_sums:
        regen_sums()
        return 0

    print(f"[verify_tuka1941] Verifying target bundle in {HERE.name} (strict_lf={args.strict_lf}) ...")
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    raw_sums = sums_path.read_bytes()
    assert not raw_sums.startswith(b"\xef\xbb\xbf"), "UTF-8 BOM in SHA256SUMS.txt"
    if args.strict_lf:
        assert b"\r\n" not in raw_sums, "CRLF in SHA256SUMS.txt"

    expected: dict[str, str] = {}
    for ln in sums_path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            h, rel = ln.split("  ", 1)
            assert rel not in LIVING and rel != "SHA256SUMS.txt", f"Living/meta file must not be in SHA256SUMS.txt: {rel}"
            expected[rel] = h

    actual = list_bundle_files()
    for rel in actual:
        p = HERE / rel
        assert p.suffix.lower() not in FORBIDDEN_EXTS, f"Forbidden media/PDF inside bundle: {rel}"
        raw = p.read_bytes()
        if p.suffix.lower() in TEXT_EXTS:
            assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM in {rel}"
            if args.strict_lf:
                assert b"\r\n" not in raw, f"CRLF in {rel}"
            txt = raw.decode("utf-8")
            if rel not in LIVING:
                assert "\u2014" not in txt and "\u2013" not in txt, f"Unicode em/en-dash in {rel}"
            if p.name != "verify_tuka1941.py":
                assert not re.search(r"[A-Za-z]:\\|/Users/|/home/", txt), f"Local path in {rel}"
                low = txt.lower()
                for bad in FORBIDDEN_CODENAMES:
                    assert not re.search(r"\b" + re.escape(bad) + r"\b", low), f"Forbidden codename {bad!r} in {rel}"
        if rel in LIVING:
            continue
        assert rel in expected, f"Unlisted file: {rel}"
        assert norm_hash(p) == expected[rel], f"SHA-256 mismatch: {rel}"

    missing = sorted(set(expected) - set(actual))
    assert not missing, f"Missing files: {missing}"
    print(f"  [PASS] SHA256SUMS.txt, 0 BOM, 0 media, 0 local paths, 0 codenames across {len(actual)} files.")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["target"] == "tuka1941", f"Unexpected target: {prof.get('target')}"
    assert prof["documents"][0]["id"] == "5280", f"Unexpected doc id: {prof['documents'][0].get('id')}"
    assert prof["documents"][0]["length"]["tokens"] == 188
    assert prof["documents"][0]["length"]["distinct"] == 25
    assert prof["documents"][0]["length"]["unit"] == "letters"
    assert (HERE / "siblings_system_k.tsv").is_file(), "Missing siblings_system_k.tsv"
    print("  [PASS] profile.json target, doc id (5280), siblings_system_k.tsv, and measured token counts (188 / 25) verified.")

    rc = subprocess.run([sys.executable, str(HERE / "reproduce_controls.py"), "--verify"], capture_output=True, text=True, encoding="utf-8")
    assert rc.returncode == 0, f"reproduce_controls.py --verify failed: {rc.stderr}"
    print(f"  [PASS] {rc.stdout.strip()}")
    print("ALL CHECKS PASSED (rc = 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
