#!/usr/bin/env python3
"""Standalone bundle verifier for Cyphersolver Catalogue No. 2218 (teleki1678, Stage 11)."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = {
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
    "verification/RESULT_v1.json": "63262c1b71abb555646f0af7ed6f00aa82bcc8aa55d435c8893aa68977094eba",
    "protocol/key_k1_k4_v2.tsv": "28ee0add2c6e9d102538a540d5638021e8caa7fa65c37f04e7e01d5f39a26bb3",
    "protocol/PRE_HOLDOUT_V2_SHA256SUMS.txt": "d1b1c60e853366ed222676b7a57d13c946954a2f68dee03a6db93f910dbb4036",
    "protocol/PRE_HOLDOUT_V2_SHA256SUMS.txt.tsr": "6dee62f5dcc081cc4b862f6d1f3d288bfbead23ccd671f8f677099eccfdbf15d",
    "protocol/key_k1_k4_v3.tsv": "f8087af715e9d54f163dca5a3ddbd476ab3655c45294348b9dcc473382b61945",
    "protocol/PRE_HOLDOUT_V3_SHA256SUMS.txt": "4c6f4273544111f97b6e9a4a6ca3144bc0410d11b59788d0d8299c0c2c660437",
    "protocol/PRE_HOLDOUT_V3_SHA256SUMS.txt.tsr": "a79fdb7787877b76a9433bdb1386f8a25db431d6d224af3d24c39b6b4c45a756"
}
ORIG_SOL_LEN = 9
ORIG_SOL_SHA = "3abadac04cf3c3449c7e63d77cc15a0e37464f4bde7664bb62ea684a103b8979"
NOTES_R24_PREFIX_LEN = 10555
NOTES_R24_PREFIX_SHA = "19a0ae40d1e19cd639c5b6bb69242f84ccc7c2ffaccb188432f5254d982d56da"
BANNED_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".webp", ".pdf"}
BANNED_CODENAMES = [
    r"\bantigravity\b", r"\bclaude\b", r"\bclaude\s+opus\b", r"\bsonnet\b", r"\bhaiku\b",
    r"\bgemini\s*[234]\b", r"\bneon\b",
]


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    bad_media = [
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.suffix.lower() in BANNED_EXTS
        and not p.relative_to(HERE).as_posix().startswith("reports/audit_crops_")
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

    # (a) All 11 Stage-05 frozen v1 files + protocol v2/v3 keys & TSRs byte-for-byte untouched
    for rel, exp in FROZEN.items():
        fp = HERE / rel
        assert fp.is_file(), f"Missing frozen file: {rel}"
        assert sha256_bytes(fp.read_bytes()) == exp, f"Frozen file modified: {rel}"

    # (b) Append-only #1521 profile.json solution[] preservation
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    sol_prefix = json.dumps(prof["solution"][:ORIG_SOL_LEN], ensure_ascii=False, sort_keys=True)
    assert sha256_bytes(sol_prefix.encode("utf-8")) == ORIG_SOL_SHA, "Append-only #1521 profile.json solution[] prefix modified!"

    # (c) Byte-for-byte NOTES.md preservation through Round 24 review
    n_bytes = (HERE / "NOTES.md").read_bytes()
    assert sha256_bytes(n_bytes[:NOTES_R24_PREFIX_LEN]) == NOTES_R24_PREFIX_SHA, "NOTES.md Round 24 prefix modified!"

    # Verify reading.md spans == transcription_v3.txt segments
    r_txt = (HERE / "reading.md").read_text(encoding="utf-8")
    spans = re.findall(r"⟦([^⟧]+)⟧", r_txt[r_txt.index("## C.Tel.04"):])
    segs_n = sum(1 for ln in (HERE / "transcription_v3.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#"))
    assert len(spans) == segs_n, f"reading.md spans ({len(spans)}) != transcription_v3.txt segments ({segs_n})"

    for p in HERE.rglob("*"):
        if not p.is_file() or p.suffix.lower() in (".tsr", ".tsq", ".png", ".jpg", ".jpeg") or p.name in ("verify_2218.py", "lexicon_v1.txt"):
            continue
        txt = "\n".join(ln for ln in p.read_text(encoding="utf-8", errors="ignore").splitlines() if "maintainer review, round" not in ln)
        for pat in BANNED_CODENAMES:
            assert not re.search(pat, txt, re.I), f"Banned codename {pat} in {p.name}"

    print(f"verify_2218.py PASS: {checked} hashed files, {len(spans)} reading spans, 17 frozen v1/v2/v3 files untouched, append-only #1521 & Round 24 prefix verified, 0 CRLF, 0 codenames.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
