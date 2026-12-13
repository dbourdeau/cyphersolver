#!/usr/bin/env python3
"""Standalone Windows CRLF-tolerant bundle verifier for Cyphersolver Catalogue No. 5490 (krag1660)."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
FROZEN = {
    "protocol/key_v1.tsv": "361cb27585fc9861496d70d2bba0d779c84faabc3587233957efca15f74ab502",
    "protocol/lexicon_v1.txt": "1cd7b9f2d0dcd0305b3091d506ce455a569ffc5499661abc5c89fbe821644213",
    "protocol/PRE_HOLDOUT_KEY.sha256": "f7f3635304de2915218b4fe9501111690bdb9b467fe3f782a5d8b701e224f10d",
    "protocol/PRE_HOLDOUT_KEY.sha256.tsq": "3a5e37ee4db6036f4dee280544c103a54de3dc6ecfa9e960c4585b528f05b62c",
    "protocol/PRE_HOLDOUT_KEY.sha256.tsr": "042de36344d5bc9f74278be616533e4e0f7f0307f0118e04228cf9fb59a6ebff",
    "protocol/PRE_HOLDOUT_SHA256SUMS.txt": "71509b281b02769033adb781106b6c781750dd3c682bab687159852b8024e41b",
    "protocol/PRE_HOLDOUT_SHA256SUMS.txt.tsq": "9f6a07a8160566f24cb357c40efc1625acb724b5e3a4c557ec62b3a725da32ab",
    "protocol/PRE_HOLDOUT_SHA256SUMS.txt.tsr": "99d141cb9807232c3fd1c00c3391014a9f3f4dd6f2a525c9982a9418c5154ae5",
    "protocol/PROTOCOL_v1.json": "269397f65571605bc649dbe4c21c389fc0bcec261b917b16b86a751393f53a13",
    "protocol/SIGN-MAP_v1.tsv": "f46c56cf3fcb7c84e8138a20e0b6a2e4c405d78137c8e4a53099f1acaca9c5f0",
    "verification/holdout_v1.txt": "5cd5800fbcd94cfef5dd7d1ff358e183d87bb3ae971bdc18dba4e0d325995868",
    "verification/key_v1.tsv": "361cb27585fc9861496d70d2bba0d779c84faabc3587233957efca15f74ab502",
    "verification/lexicon_v1.txt": "1cd7b9f2d0dcd0305b3091d506ce455a569ffc5499661abc5c89fbe821644213",
    "verification/MANIFEST_v1.sha256": "ebe49e82c1ad4a273a6ee4438c1b89844d12817fcc7cb28aa289620923bb7d38",
    "verification/MANIFEST_v1.sha256.tsq": "41f78816d8abab2df19e0bba1d5f765b93d488c767fa71a5f623700e513e6747",
    "verification/MANIFEST_v1.sha256.tsr": "863f7c70e2f3f34590108c59d92025ef25f02a01883ceeda1547e34b872da976",
    "verification/PROTOCOL_v1.json": "269397f65571605bc649dbe4c21c389fc0bcec261b917b16b86a751393f53a13",
    "verification/RESULT_v1.json": "779603e9c8db935f02242a9f06adead955a03c328e1dd24e2b4c8666722a2bcd"
}
BANNED_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".webp", ".pdf", ".pyc", ".pyo"}
BANNED_CODENAMES = [
    r"\bantigravity\b", r"\bclaude\b", r"\bopus\b", r"\bsonnet\b", r"\bhaiku\b",
    r"\bgemini\s*[234]\b", r"\bneon\b",
]
EXPECTED_SPANS = 303
EXPECTED_S2_CODES = 72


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
        assert rel not in ("NOTES.md", "profile.json", "SHA256SUMS.txt"), f"Living file must not be in SHA256SUMS.txt: {rel}"
        assert "__pycache__" not in rel and not rel.endswith((".pyc", ".pyo")), f"Bytecode in SHA256SUMS.txt: {rel}"
        tp = HERE / rel
        assert tp.is_file(), f"Missing file in SHA256SUMS.txt: {rel}"
        assert sha256_lf(tp) == h, f"SHA-256 mismatch: {rel}"
        checked += 1

    for rel, exp in FROZEN.items():
        fp = HERE / rel
        assert fp.is_file(), f"Missing frozen file: {rel}"
        assert sha256_lf(fp) == exp, f"Frozen file modified: {rel}"

    r_txt = read_text_lf(HERE / "reading.md")
    n_sp = len(re.findall(r"⟦([^⟧]+)⟧", r_txt))
    assert n_sp == EXPECTED_SPANS, f"reading.md spans ({n_sp}) != {EXPECTED_SPANS}"

    rep = json.loads(read_text_lf(HERE / "replay.json"))
    assert rep["words"]["exact"] == 303 and rep["words"]["counted"] == 500, f"Unexpected replay.json words: {rep['words']}"

    key_s2 = {}
    for ln in read_text_lf(HERE / "key.tsv").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        c, v = ln.split("\t", 1)
        if int(c) >= 100:
            key_s2[c] = v
    assert len(key_s2) == EXPECTED_S2_CODES, f"key.tsv S2 count ({len(key_s2)}) != {EXPECTED_S2_CODES}"

    la_lines = {}
    for ln in read_text_lf(HERE / "LETTER-A.md").splitlines():
        m = re.match(r"^- `([^`]+)`\s+(.*)$", ln)
        if m:
            la_lines[m.group(1)] = m.group(2)

    lac_rows = [ln.split("\t") for ln in read_text_lf(HERE / "LETTER-A-CODES.tsv").splitlines()[1:] if ln.strip()]
    assert len(lac_rows) == EXPECTED_S2_CODES, f"LETTER-A-CODES.tsv rows ({len(lac_rows)}) != {EXPECTED_S2_CODES}"
    assert [r[0] for r in lac_rows] == sorted(key_s2.keys(), key=int), "LETTER-A-CODES.tsv codes mismatch key.tsv"
    n_la_checked = 0
    for code, kval, cword, unit, cloc, floc, in1193, _ctx in lac_rows:
        assert key_s2[code] == kval, f"key_value mismatch for {code}"
        assert in1193 in ("yes", "no"), f"Bad in_dudout_1193 value: {in1193}"
        if unit == "261375":
            assert cloc in la_lines, f"Missing clear_frame_line {cloc} in LETTER-A.md"
            assert floc in la_lines, f"Missing cipher_frame_line {floc} in LETTER-A.md"
            if kval != "-":
                assert cword.lower() in la_lines[cloc].lower(), f"clear_word '{cword}' not in {cloc}"
            assert re.search(rf"(?<!\d){re.escape(code)}(?!\d)", la_lines[floc]), f"code '{code}' not in {floc}"
            n_la_checked += 1

    for p in HERE.rglob("*"):
        if not p.is_file() or p.suffix.lower() in (".tsr", ".tsq") or p.name in ("verify_5490.py", "lexicon_v1.txt"):
            continue
        txt = read_text_lf(p)
        for pat in BANNED_CODENAMES:
            assert not re.search(pat, txt, re.I), f"Banned codename {pat} in {p.name}"
        if p.suffix.lower() in (".md", ".txt", ".tsv", ".json"):
            assert "\u2014" not in txt and "\u2013" not in txt, f"Em/en-dash found in {p.name}"

    print(
        f"verify_5490.py PASS: {checked} hashed files, {n_sp} reading spans, {EXPECTED_S2_CODES} S2 codes "
        f"({n_la_checked} verified in LETTER-A.md), {len(FROZEN)} frozen files untouched, "
        f"CRLF-tolerant, 0 bytecode/media, 0 codenames, 0 em/en-dashes."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
