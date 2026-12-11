#!/usr/bin/env python3
"""Standalone bundle verifier for Cyphersolver Catalogue Nos. 4833 & 4834 (sapieha1733)."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = {
    "protocol/PRE_4833_v2.sha256": "e7af345b49fdb0c11e8c29e4ec68789e8b4c4492f889186aa48207ef2bfde4df",
    "protocol/PRE_4833_v2.sha256.tsq": "da093750f07faf7e4b7fd04ae9da7d67b98601f1ac6a21e0ec6a29fc03a3f465",
    "protocol/PRE_4833_v2.sha256.tsr": "95d37a02193d4bb55c1cbbec5f81aeab9e4b19152f10cbce107ee852a9e8db69",
    "protocol/PRE_UNMASK_v1.sha256": "81b98996f8c4a90215b1309066a68a44ac62628e3333e9b680ee9acf1a1fc70f",
    "protocol/PRE_UNMASK_v1.sha256.tsq": "ad899f53f1a320447d115dedd04d0af9aac9b33edf4d73fb3e726447a7caebba",
    "protocol/PRE_UNMASK_v1.sha256.tsr": "65f9801112104c9ee3fb40df9a8d157c16a8861c9c26828b41078a227e84b8f9",
    "protocol/PROTOCOL_PRE_UNMASK_v1.json": "683e57c36d058fba3988f71d4dae86c0368df2879cd7e8996ecd2784b197bafe",
    "protocol/key_p197_v1.tsv": "7d8f13c83c65bb6e2642a5c0c068abb1814afb1f9d870efddca07ad23d2c238c",
    "protocol/key_v2.tsv": "75f6ef23bbcd62acc3b73e95296c1240b25e83492bb7240b12d7d6e7d2fec948",
    "protocol/lexicon_v1.txt": "23914696005a77f058b3ba1458b0ce04f26c6be60bc2ca7a221baf4d3219240b",
    "protocol/p197_transcription_v1.txt": "1723ede5e851d68f8f674261355c8debcb9b303da46ecc76468569bbfaa68f0c",
    "verification/MANIFEST_v1.sha256": "7ef177debd1949f10517d75dc4ae8545888f5c526697787ae6f3479bb0c1ac2c",
    "verification/MANIFEST_v1.sha256.tsq": "3efc28120e2e3326a649cc80fe38f09e81bebe26c4fa92c32487d94ca982d5d6",
    "verification/MANIFEST_v1.sha256.tsr": "1bc9049f242e16f310f95ce0405fc317db13d4926eec29a26cae7924dcc1a50e",
    "verification/MANIFEST_v2.sha256": "3689f33d85c47a229961ec4d6edb71425e4bb0d11f235a4a9cc2d8bc2620eb60",
    "verification/MANIFEST_v2.sha256.tsq": "6465f61c0d161ec6aee53924263b8528328f7f526de16f4e360926e5b49bb020",
    "verification/MANIFEST_v2.sha256.tsr": "469709901d26b94913254ba3f032698eb7316967bcd9be25b1b68699143de047",
    "verification/PROTOCOL_v1.json": "ac3ccd556f15ccca6673f0683e434c54bfd4621e0faeaee62467851823db0bc3",
    "verification/PROTOCOL_v2.json": "10387869d4ed46f39edb8df2365c55b59e25c98e37a6ec7e875151b4475e4e95",
    "verification/RESULT_v1.json": "c393fa3b984dbea1295ad679b026a99470cc62aa07c92be3c78f5212a26aeeaa",
    "verification/RESULT_v2.json": "ff6b849b397cf3d2a7204a2444c1b14b78346ccae3abfe82bbfbd7d5803ff1a7",
    "verification/holdout_v1.txt": "eda18d623730177b967da4b9228c89b7fdb185cabf4146c23407d6fb945ec2c4",
    "verification/holdout_v2.txt": "10934f001ec9be5a266b744151a338781c1f95f753a9e6e1577d40cd8e4f2ae6",
    "verification/key_p197_v1.tsv": "7d8f13c83c65bb6e2642a5c0c068abb1814afb1f9d870efddca07ad23d2c238c",
    "verification/key_v2.tsv": "75f6ef23bbcd62acc3b73e95296c1240b25e83492bb7240b12d7d6e7d2fec948",
    "verification/lexicon_v1.txt": "23914696005a77f058b3ba1458b0ce04f26c6be60bc2ca7a221baf4d3219240b"
}
BANNED_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".webp", ".pdf"}
BANNED_CODENAMES = [
    r"\bantigravity\b", r"\bclaude\b", r"\bopus\b", r"\bsonnet\b", r"\bhaiku\b",
    r"\bgemini\s*[234]\b", r"\bneon\b",
]
EXPECTED_SPANS = 57


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    bad_media = [
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.suffix.lower() in BANNED_EXTS
        and not p.relative_to(HERE).as_posix().startswith("reports/audit_crops/")
    ]
    assert not bad_media, f"Unwhitelisted media files in bundle: {bad_media}"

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
        assert rel not in ("NOTES.md", "profile.json", "SHA256SUMS.txt"), f"Living file must not be in SHA256SUMS.txt: {rel}"
        tp = HERE / rel
        assert tp.is_file(), f"Missing file in SHA256SUMS.txt: {rel}"
        assert sha256_bytes(tp.read_bytes()) == h, f"SHA-256 mismatch: {rel}"
        checked += 1

    for rel, exp in FROZEN.items():
        fp = HERE / rel
        assert fp.is_file(), f"Missing frozen file: {rel}"
        assert sha256_bytes(fp.read_bytes()) == exp, f"Frozen file modified: {rel}"

    r_txt = (HERE / "reading.md").read_text(encoding="utf-8")
    n_sp = len(re.findall(r"⟦([^⟧]+)⟧", r_txt))
    assert n_sp == EXPECTED_SPANS, f"reading.md spans ({n_sp}) != {EXPECTED_SPANS}"

    for p in HERE.rglob("*"):
        if not p.is_file() or p.suffix.lower() in (".tsr", ".tsq", ".png", ".jpg", ".jpeg") or p.name in ("verify_4834.py", "lexicon_v1.txt"):
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for pat in BANNED_CODENAMES:
            assert not re.search(pat, txt, re.I), f"Banned codename {pat} in {p.name}"

    print(f"verify_4834.py PASS: {checked} hashed files, {n_sp} reading spans, {len(FROZEN)} frozen v1/v2 files untouched, 0 CRLF, 0 codenames.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
