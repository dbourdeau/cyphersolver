#!/usr/bin/env python3
"""Self-contained CRLF-safe integrity & parity verifier for obregon1916_calles (#5774)."""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
UNLOCKED = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
BANNED_PATHS = ("C:\\", "/Users/", "c:\\")
BANNED_CODENAMES = ("neon", "carbon", "hydrogen", "opus 5", "claude-3", "gpt-5")


def sha256_lf(p: pathlib.Path) -> str:
    data = p.read_bytes()
    if p.suffix.lower() not in (".tsq", ".tsr", ".png", ".pdf", ".zip"):
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    # 1. Verify SHA256SUMS.txt completeness & exact hashes (excluding UNLOCKED)
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    expected: dict[str, str] = {}
    for ln in sums_path.read_bytes().replace(b"\r\n", b"\n").decode("utf-8").splitlines():
        if not ln.strip():
            continue
        h, rel = ln.split("  ", 1)
        assert rel not in UNLOCKED, f"Unlocked file must not be in SHA256SUMS.txt: {rel}"
        expected[rel] = h

    actual_files = sorted(
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.name not in UNLOCKED and "__pycache__" not in p.parts
    )
    assert sorted(expected.keys()) == actual_files, f"Manifest mismatch: {set(expected) ^ set(actual_files)}"
    for rel, h in expected.items():
        got = sha256_lf(HERE / rel)
        assert got == h, f"SHA-256 mismatch on {rel}: {got} != {h}"

    # 2. Verify unlocked files exist & profile.json is valid JSON
    assert (HERE / "NOTES.md").is_file(), "Missing NOTES.md"
    prof = json.loads((HERE / "profile.json").read_bytes().replace(b"\r\n", b"\n").decode("utf-8"))
    assert prof["target"] == "obregon1916_calles"
    assert "reading_review" not in json.dumps(prof), "Self-graded reading_review forbidden"

    # 3. Verify zero local paths & zero model codenames in text files
    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix.lower() in (".txt", ".md", ".tsv", ".json", ".py") and p.name not in ("verify_5774.py", "lexicon_es_v1.txt"):
            txt = p.read_bytes().replace(b"\r\n", b"\n").decode("utf-8", errors="ignore")
            for bp in BANNED_PATHS:
                assert bp not in txt, f"Local path {bp!r} found in {p.name}"
            low = txt.lower()
            for bc in BANNED_CODENAMES:
                assert bc not in low, f"Model codename {bc!r} found in {p.name}"

    # 4. Verify frames.tsv 64-hex SHA-256 entropy
    frames_lines = (HERE / "frames.tsv").read_bytes().replace(b"\r\n", b"\n").decode("utf-8").splitlines()
    assert len(frames_lines) >= 3
    for ln in frames_lines[1:]:
        h = ln.split("\t")[-1].strip()
        assert re.fullmatch(r"[0-9a-f]{64}", h), f"Invalid SHA-256 in frames.tsv: {h}"

    # 5. Cross-file token parity (transcription.txt vs validation.tsv vs key.tsv)
    trans = (HERE / "transcription.txt").read_bytes().replace(b"\r\n", b"\n").decode("utf-8")
    t_toks = []
    for raw in trans.splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        for part in re.split(r"(\{[^}]*\})", s):
            if not part.strip() or (part.startswith("{") and part.endswith("}")):
                continue
            t_toks.extend(re.findall(r"\b\d{2}\b", part))
    v_toks = [
        ln.split("\t")[0].strip()
        for ln in (HERE / "validation.tsv").read_bytes().replace(b"\r\n", b"\n").decode("utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    assert t_toks == v_toks and len(t_toks) == 29, f"Token parity mismatch: {len(t_toks)} vs {len(v_toks)}"

    # 6. Explicit RESULT_v1.json verdict check
    res = json.loads((HERE / "verification" / "RESULT_v1.json").read_bytes().replace(b"\r\n", b"\n").decode("utf-8"))
    assert res["verdict"] in ("VALIDATED", "NOT VALIDATED")
    print(f"verify_5774: PASS ({len(expected)} hashed files, 29/29 token parity, RESULT_v1 verdict={res['verdict']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
