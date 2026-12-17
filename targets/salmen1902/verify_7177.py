#!/usr/bin/env python3
"""Standalone, CRLF-safe, zero-dependency verifier for salmen1902 (Catalogue #7177) bundle."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXCLUDED_FROM_SUMS = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
FORBIDDEN_EXTS = {".png", ".jpg", ".jpeg", ".pdf", ".tif", ".tiff"}
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
PROSE_FILES = {"reading.md", "translation.md"}
LEAK_RE = re.compile(r"(?:(?<![A-Za-z])[A-Za-z]:\\|(?<![A-Za-z])[A-Za-z]:/|/Users/|/home/)")


def sha256_lf(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def main() -> int:
    # 1. Verify SHA256SUMS.txt completeness and hashes (CRLF-safe; NOTES.md, profile.json, SHA256SUMS.txt unlocked)
    sums_p = HERE / "SHA256SUMS.txt"
    assert sums_p.is_file(), "Missing SHA256SUMS.txt"
    listed = set()
    for ln in sums_p.read_text(encoding="utf-8").replace("\r\n", "\n").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        expected, rel = ln.split("  ", 1)
        assert rel not in EXCLUDED_FROM_SUMS, f"Unlocked file must not be in SHA256SUMS.txt: {rel}"
        p = HERE / rel
        assert p.is_file(), f"Missing file from SHA256SUMS.txt: {rel}"
        actual = sha256_lf(p)
        assert actual == expected, f"SHA-256 mismatch for {rel}: {actual} != {expected}"
        listed.add(rel)

    expected_files = {
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.relative_to(HERE).as_posix() not in EXCLUDED_FROM_SUMS
    }
    assert listed == expected_files, f"SHA256SUMS.txt incomplete: missing={sorted(expected_files - listed)}, extra={sorted(listed - expected_files)}"

    # 2. Check all files in bundle: no forbidden binaries, no BOM, no leaked host paths, no em/en-dashes in prose
    for p in sorted(HERE.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        rel = p.relative_to(HERE).as_posix()
        assert p.suffix.lower() not in FORBIDDEN_EXTS, f"Forbidden binary in bundle: {rel}"
        if p.suffix.lower() in TEXT_EXTS:
            raw = p.read_bytes()
            assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {rel}"
            txt = raw.decode("utf-8")
            if rel != "verify_7177.py":
                m = LEAK_RE.search(txt)
                assert not m, f"Leaked absolute host path in {rel}: {m.group(0)!r}"
            if rel in PROSE_FILES:
                assert "\u2014" not in txt and "\u2013" not in txt, f"Em/en-dash found in {rel}"

    # 3. Verify profile.json basic structure (leaving outcome unlocked for maintainer edits)
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["schema_version"] == 1
    assert prof["target"] == "salmen1902"

    # 4. Verify RESULT_v1.json verdict explicitly
    res = json.loads((HERE / "verification" / "RESULT_v1.json").read_text(encoding="utf-8"))
    assert res["tool"] == "cyphersolver-holdout/1"
    assert res["dry_run"] is False
    assert res["verdict"] == "NOT VALIDATED"
    assert res["controls"]["n"] == 9999
    assert res["controls"]["at_or_above_real"] == 0

    # 5. Strict replay.py <-> decryption.txt <-> validation.tsv <-> replay.json parity
    spec = importlib.util.spec_from_file_location("salmen_replay_chk", str(HERE / "replay.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    key = mod._load_key()
    mech_words = mod.mechanical()[0][1]

    # Check decryption.txt word-for-word parity
    dec_body = "\n".join(
        ln for ln in (HERE / "decryption.txt").read_text(encoding="utf-8").replace("\r\n", "\n").splitlines()
        if ln.strip() and not ln.startswith("#")
    )
    dec_tokens = re.findall(r"\[\?\.\.\.\]|[a-zäöüß]+", dec_body)
    expected_dec = ["[?...]" if w == [("?", None)] else "".join(v for _, v in w) for w in mech_words]
    assert dec_tokens == expected_dec, f"decryption.txt mismatch: {dec_tokens} != {expected_dec}"

    # Check validation.tsv row-for-row parity
    val_rows = [
        tuple(ln.split("\t"))
        for ln in (HERE / "validation.tsv").read_text(encoding="utf-8").replace("\r\n", "\n").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    expected_val = []
    for w in mech_words:
        for c, v in w:
            if v is None:
                expected_val.append(("?", "?"))
            else:
                bc = c.replace("\u0308", "")
                expected_val.append((bc, key[bc]))
    assert val_rows == expected_val, f"validation.tsv mismatch: {len(val_rows)} vs {len(expected_val)}"

    # Check replay.json unit counts parity
    rj = json.loads((HERE / "replay.json").read_text(encoding="utf-8"))
    n_valued = sum(1 for w in mech_words for _, v in w if v is not None)
    n_noval = sum(1 for w in mech_words for _, v in w if v is None)
    assert rj["units"]["counted"] == n_valued, f"replay.json units.counted {rj['units']['counted']} != {n_valued}"
    assert rj["units"]["no-value"] == n_noval, f"replay.json units.no-value {rj['units']['no-value']} != {n_noval}"

    print(
        f"verify_7177.py: ALL CHECKS PASSED "
        f"({len(listed)}/{len(expected_files)} hashed files OK, CRLF-safe, 0 leaked paths, "
        f"replay<->decryption<->validation parity={n_valued}+{n_noval}, RESULT_v1 verdict={res['verdict']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
