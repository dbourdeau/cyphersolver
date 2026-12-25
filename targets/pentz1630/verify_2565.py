#!/usr/bin/env python3
"""Standalone Windows CRLF-tolerant bundle verifier for Cyphersolver Catalogue No. 2565 (pentz1630).

Maintainer-friendly: does NOT lock prose, Status lines, or field values inside NOTES.md or profile.json
(which maintainers edit at merge time, e.g. Status: or reading_review).
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
FROZEN = {
    "transcription_v1.txt": "2cbdbb6784744fbeeca09bf9acfce7c0e8660aa0ee3fd886c3bb5df8a09efc7a",
    "protocol/key_v1.tsv": "273bdecb6f0956a336b1308194baf6a39de1f852ccfc9ef46f05a5416866a719",
    "protocol/lexicon_v1.txt": "6c4dee675b3f33aa05c397e56e3c00e9bc40eb833571003155391acad4555324",
    "protocol/PRE_HOLDOUT_KEY.sha256": "973f4cbece6d71e50d95f70a46317529404fc7e0a35323c5e583de8eb6110f5a",
    "protocol/PRE_HOLDOUT_KEY.sha256.tsq": "0fbdf6373a579d7d7e40b24028251bad872865d36c4559fafb9dbd2a7695d496",
    "protocol/PRE_HOLDOUT_KEY.sha256.tsr": "bed4af8d495d136507aba1c6e19d1d208823a17c10339f2bb0cfde3f8914cd97",
    "protocol/PRE_HOLDOUT_SHA256SUMS.txt": "23f3a6c9e7164bcb34abac69417a6a20acfb61ce9fee72f77a0a82a7a5f7f1c6",
    "protocol/PRE_HOLDOUT_SHA256SUMS.txt.tsq": "a6b578a386a7d29f04d180c2f52428dfb3e04f9c9789954f98b1656b58d69bf5",
    "protocol/PRE_HOLDOUT_SHA256SUMS.txt.tsr": "30fa2843e7d271da5165313a185530069376fe8c7f9267203c294339b6800ff6",
    "protocol/PROTOCOL_v1.json": "a34942329eb73d45a410315493a8ad31e751e125d68fcc0fc8bbf7e180625be4",
    "protocol/SIGN-MAP_v1.tsv": "cc4200f34ab2bb2674e5c8972264a20b12e05281b8d62314f2addcb8cfe0601d",
    "verification/holdout_v1.txt": "442b66b20cff7d55df38c1ab70e04452df4a62897045fd3a61048b8821ab87ae",
    "verification/key_v1.tsv": "273bdecb6f0956a336b1308194baf6a39de1f852ccfc9ef46f05a5416866a719",
    "verification/lexicon_v1.txt": "6c4dee675b3f33aa05c397e56e3c00e9bc40eb833571003155391acad4555324",
    "verification/MANIFEST_v1.sha256": "aedc9e38df5c5978b307a873872e348f0fe7da69d270566727fce713478bfef7",
    "verification/MANIFEST_v1.sha256.tsq": "1aac4dad0d93e98f5db38b8ebb7a2051f6b89e5e43840ca7f12d5a8705fd1563",
    "verification/MANIFEST_v1.sha256.tsr": "f532429e1f687ae526a59cfa8d2056990a491a36f8da8b232620487063603465",
    "verification/PROTOCOL_v1.json": "a34942329eb73d45a410315493a8ad31e751e125d68fcc0fc8bbf7e180625be4",
    "verification/RESULT_v1.json": "6eafb33d9e0ff0bc111aac90e0c1718ea89ea1554511f48d814e0d62d710c65c"
}
BANNED_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".webp", ".pdf", ".pyc", ".pyo"}
BANNED_CODENAMES = [
    r"\bantigravity\b", r"\bclaude\b", r"\bopus\b", r"\bsonnet\b", r"\bhaiku\b",
    r"\bgemini\s*[234]\b", r"\bneon\b",
]
BANNED_NONWORDS = ["alfeldlt", "uorwange", "hertoen"]
EXPECTED_SPANS = 108
EXPECTED_EXACT = 102
EXPECTED_COUNTED = 111
EXPECTED_KEY_ENTRIES = 33
EXPECTED_REVISIONS = 52


def read_text_lf(p: Path) -> str:
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


def sha256_lf(p: Path) -> str:
    b = p.read_bytes()
    if p.suffix.lower() not in (".tsr", ".tsq"):
        b = b.replace(b"\r\n", b"\n")
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    bad_files = [
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and (p.suffix.lower() in BANNED_EXTS or "__pycache__" in p.parts)
    ]
    assert not bad_files, f"Unwhitelisted media/bytecode files in bundle: {bad_files}"
    assert not (HERE / "WORKLOG.md").exists(), "WORKLOG.md must live outside bundle/"

    for p in HERE.rglob("*"):
        if not p.is_file() or p.suffix.lower() in (".tsr", ".tsq"):
            continue
        raw = p.read_bytes()
        assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM in {p.name}"

    sums = HERE / "SHA256SUMS.txt"
    assert sums.is_file(), "Missing SHA256SUMS.txt"
    checked = 0
    for ln in read_text_lf(sums).splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        h, rel = ln.split("  ", 1)
        assert rel not in ("NOTES.md", "profile.json", "SHA256SUMS.txt"), f"Excluded file in SHA256SUMS.txt: {rel}"
        assert "__pycache__" not in rel and not rel.endswith((".pyc", ".pyo")), f"Bytecode in SHA256SUMS.txt: {rel}"
        tp = HERE / rel
        assert tp.is_file(), f"Missing file in SHA256SUMS.txt: {rel}"
        assert sha256_lf(tp) == h, f"SHA-256 mismatch: {rel}"
        checked += 1

    for rel, exp in FROZEN.items():
        fp = HERE / rel
        assert fp.is_file(), f"Missing frozen file: {rel}"
        assert sha256_lf(fp) == exp, f"Frozen file modified: {rel}"

    # Verify profile.json is valid JSON (do NOT lock maintainer-edited fields or NOTES.md prose)
    json.loads(read_text_lf(HERE / "profile.json"))

    r_txt = read_text_lf(HERE / "reading.md")
    n_sp = len(re.findall(r"⟦([^⟧]+)⟧", r_txt))
    assert n_sp == EXPECTED_SPANS, f"reading.md spans ({n_sp}) != {EXPECTED_SPANS}"
    for nw in BANNED_NONWORDS:
        assert nw not in r_txt, f"Fake non-word {nw} found in reading.md"
    assert "{thun,}." not in r_txt, "Double punctuation {thun,}. found in reading.md"

    rep = json.loads(read_text_lf(HERE / "replay.json"))
    assert rep["words"]["exact"] == EXPECTED_EXACT and rep["words"]["counted"] == EXPECTED_COUNTED, f"Unexpected replay.json words: {rep['words']}"
    assert rep["words"]["silent"] == 0 and rep["words"]["dropped"] == 0, f"Unmarked/dropped words in replay.json: {rep['words']}"

    key_entries = [ln for ln in read_text_lf(HERE / "key.tsv").splitlines() if ln.strip() and not ln.startswith("#")]
    assert len(key_entries) == EXPECTED_KEY_ENTRIES, f"key.tsv count ({len(key_entries)}) != {EXPECTED_KEY_ENTRIES}"

    rev_rows = [ln for ln in read_text_lf(HERE / "post_holdout_revisions.tsv").splitlines()[1:] if ln.strip()]
    assert len(rev_rows) == EXPECTED_REVISIONS, f"post_holdout_revisions.tsv rows ({len(rev_rows)}) != {EXPECTED_REVISIONS}"

    ctrl_txt = read_text_lf(HERE / "reproduce_controls.py")
    assert "C:\\" not in ctrl_txt, "Local Windows path found in reproduce_controls.py"

    for p in HERE.rglob("*"):
        if not p.is_file() or p.suffix.lower() in (".tsr", ".tsq") or p.name in ("verify_2565.py", "lexicon_v1.txt"):
            continue
        txt = read_text_lf(p)
        for pat in BANNED_CODENAMES:
            assert not re.search(pat, txt, re.I), f"Banned codename {pat} in {p.name}"
        if p.suffix.lower() in (".md", ".txt", ".tsv", ".json"):
            assert "\u2014" not in txt and "\u2013" not in txt, f"Em/en-dash found in {p.name}"

    print(
        f"verify_2565.py PASS: {checked} hashed files, {EXPECTED_EXACT}/{EXPECTED_COUNTED} ({100.0*EXPECTED_EXACT/EXPECTED_COUNTED:.1f}%) exact words, "
        f"{rep['units']['exact']}/{rep['units']['counted']} ({rep['units']['exact_pct']}%) exact units, "
        f"{EXPECTED_KEY_ENTRIES} key entries, {EXPECTED_REVISIONS} revisions, {len(FROZEN)} frozen v1 files untouched, "
        f"CRLF-tolerant, maintainer-editable NOTES.md/profile.json unlocked, 0 bytecode/media, 0 codenames, 0 em/en-dashes."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
