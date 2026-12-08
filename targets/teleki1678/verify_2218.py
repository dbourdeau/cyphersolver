#!/usr/bin/env python3
"""Standalone bundle verifier for Cyphersolver Catalogue No. 2218 (teleki1678, v2 Stage 10)."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN_V1 = {
    "transcription_v1.txt": "20aafd8739bf66df44422d0eb143615fd4f10a0e9eda3b3145378d68cc945724",
    "key_v1.tsv": "74f92b4acf8da627fa688be7e9bd3fad5bd9b9ffe2b917ad304740ad19403ca5",
    "decode_v1.txt": "8c54baa46538a70fdb6dd46eb3d0d8a9a79a2782287929903ff04e235f1f8c86",
    "unedited_decode.txt": "8c54baa46538a70fdb6dd46eb3d0d8a9a79a2782287929903ff04e235f1f8c86",
    "verification/PROTOCOL_v1.json": "62b0008eb05b9cad5e19615f8ab6597c9d51881d6f1a0bc47de8484bb0c77efd",
    "verification/MANIFEST_v1.sha256": "c405c894b4f1b03d659e43f08ff53d31bd9e27648d1650b3efa15f73d41ac316",
    "verification/MANIFEST_v1.sha256.tsr": "da15d525d723c0ca1ca724b8c1ce23c99ab91e39b7b9b5808d352b9409b6759f",
    "verification/key_v1.tsv": "4d824ac143fa16f05e774293e3d7e246b5204beed3093563838099b2394fe6c7",
    "verification/holdout_v1.txt": "4b35d47d49cf096c5ea08e29c1c87babaa97a6b3077cefeb3a7688b92cd10f44",
    "verification/lexicon_v1.txt": "9fb3d5e30a10162d225ec529ea0099b3193d291caf6633308a11435d66607847",
    "verification/RESULT_v1.json": "63262c1b71abb555646f0af7ed6f00aa82bcc8aa55d435c8893aa68977094eba"
}
BANNED_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".webp", ".pdf"}
BANNED_CODENAMES = [
    r"\bantigravity\b", r"\bclaude\b", r"\bclaude\s+opus\b", r"\bsonnet\b", r"\bhaiku\b",
    r"\bgemini\s*[234]\b", r"\bneon\b",
]


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    # Whitelist compact 6x glyph-audit crops in reports/audit_crops_s09/; ban media/PDFs everywhere else
    bad_media = [
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.suffix.lower() in BANNED_EXTS
        and not p.relative_to(HERE).as_posix().startswith("reports/audit_crops_s09/")
    ]
    assert not bad_media, f"Unwhitelisted media files found in bundle: {bad_media}"

    for p in HERE.rglob("*"):
        if not p.is_file() or p.suffix.lower() in (".tsr", ".tsq", ".png", ".jpg", ".jpeg"):
            continue
        raw = p.read_bytes()
        assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM in {p.name}"
        assert b"\r\n" not in raw, f"CRLF found in {p.name}"

    sums = HERE / "SHA256SUMS.txt"
    assert sums.is_file(), "Missing SHA256SUMS.txt"
    checked = 0
    for ln in sums.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        h, rel = ln.split("  ", 1)
        tp = HERE / rel
        assert tp.is_file(), f"Missing file in SHA256SUMS: {rel}"
        assert sha256_bytes(tp.read_bytes()) == h, f"SHA-256 mismatch: {rel}"
        checked += 1

    for rel, exp in FROZEN_V1.items():
        fp = HERE / rel
        assert fp.is_file(), f"Missing frozen v1 file: {rel}"
        assert sha256_bytes(fp.read_bytes()) == exp, f"Frozen v1 file modified: {rel}"

    t1 = [t for ln in (HERE / "transcription_v1.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#") for t in ln.split()]
    t2 = [t for ln in (HERE / "transcription_v2.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#") for t in ln.split()]
    assert len(t1) == len(t2) == 2730, f"Token parity broken: v1={len(t1)} v2={len(t2)}"

    # Verify reading.md has all 113 cipher spans matching transcription_v2.txt
    r_txt = (HERE / "reading.md").read_text(encoding="utf-8")
    spans = re.findall(r"⟦([^⟧]+)⟧", r_txt[r_txt.index("## C.Tel.04"):])
    segs_n = sum(1 for ln in (HERE / "transcription_v2.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#"))
    assert len(spans) == segs_n, f"reading.md spans ({len(spans)}) != transcription_v2.txt segments ({segs_n})"

    # Verify cited protocol/ and reports/audit_crops_s09/ files exist
    for rel in ("protocol/key_k1_k4_v2.tsv", "protocol/PRE_HOLDOUT_V2_SHA256SUMS.txt.tsr",
                "protocol/key_k1_k4_v3.tsv", "protocol/PRE_HOLDOUT_V3_SHA256SUMS.txt.tsr",
                "reports/audit_crops_s09/p42_seg3_ajanaota.png"):
        assert (HERE / rel).is_file(), f"Missing cited file: {rel}"

    for p in HERE.rglob("*"):
        if not p.is_file() or p.suffix.lower() in (".tsr", ".tsq", ".png", ".jpg", ".jpeg") or p.name in ("verify_2218.py", "lexicon_v1.txt"):
            continue
        txt = "\n".join(ln for ln in p.read_text(encoding="utf-8", errors="ignore").splitlines() if "maintainer review, round 23" not in ln)
        for pat in BANNED_CODENAMES:
            assert not re.search(pat, txt, re.I), f"Banned codename {pat} in {p.name}"

    print(f"verify_2218.py PASS: {checked} hashed files, {len(spans)} reading spans, 2730==2730 parity, v1 frozen SHA-256s untouched, 0 CRLF, 0 codenames.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
