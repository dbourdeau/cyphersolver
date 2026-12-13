#!/usr/bin/env python3
"""Standalone self-contained verifier for obregon1923 (#5510, FAPECFT inv. 786 (5), fols. 241-243)."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXCLUDED = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
TEXT_EXTS = {".py", ".json", ".md", ".txt", ".tsv", ".sha256"}


def sha256_lf(p: Path) -> str:
    raw = p.read_bytes()
    if p.suffix.lower() in TEXT_EXTS:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    # 1. Verify SHA256SUMS.txt
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    listed = set()
    for ln in sums_path.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        digest, rel = ln.split(None, 1)
        rel = rel.strip()
        assert rel not in EXCLUDED, f"Forbidden file in SHA256SUMS.txt: {rel}"
        fp = HERE / rel
        assert fp.is_file(), f"Missing file listed in SHA256SUMS.txt: {rel}"
        got = sha256_lf(fp)
        assert got == digest, f"SHA-256 mismatch for {rel}: expected {digest}, got {got}"
        listed.add(rel)
    print(f"[OK] SHA256SUMS.txt verified ({len(listed)} files; NOTES.md/profile.json/SHA256SUMS.txt excluded)")

    # 2. Verify zero CRLF on text files
    crlf = [
        str(fp.relative_to(HERE))
        for fp in HERE.rglob("*")
        if fp.is_file() and "__pycache__" not in fp.parts and fp.suffix.lower() in TEXT_EXTS and b"\r\n" in fp.read_bytes()
    ]
    assert not crlf, f"CRLF found in: {crlf}"
    print("[OK] Zero CRLF line endings across bundle text files")

    # 3. Verify mechanical decryption parity & cipher_chars.txt
    key = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if ln.strip() and not ln.startswith("#"):
            c, v = ln.split("\t")[:2]
            key[c.strip()] = v.strip()
    assert len(key) == 20, f"Expected 20 key entries, got {len(key)}"

    trans = (HERE / "transcription.txt").read_text(encoding="utf-8")
    out_lines = []
    chars_all = []
    for raw in trans.splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            out_lines.append(s)
            continue
        rebuilt = []
        for part in re.split(r"(\{[^}]*\})", s):
            if not part.strip():
                continue
            if part.strip().startswith("{") and part.strip().endswith("}"):
                rebuilt.append(part.strip())
            else:
                toks = []
                for tok in part.split():
                    letters = re.sub(r"[^A-Za-z]", "", tok).lower()
                    if letters:
                        chars_all.extend(list(letters))
                        dec = "".join(key[c] for c in letters)
                        if tok.endswith("."):
                            dec += "."
                        toks.append(dec)
                if toks:
                    rebuilt.append(" ".join(toks))
        out_lines.append(" ".join(rebuilt))
    assert "\n".join(out_lines) + "\n" == (HERE / "decryption.txt").read_text(encoding="utf-8")
    cchars = [
        c for ln in (HERE / "cipher_chars.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
        for c in ln.split()
    ]
    assert cchars == chars_all and len(chars_all) == 139 and len(set(chars_all)) == 20
    print("[OK] Mechanical decryption & cipher_chars.txt 100% parity (139 chars, 20 distinct types)")

    # 4. Verify frames.tsv, replay.json, profile.json
    flines = (HERE / "frames.tsv").read_text(encoding="utf-8").splitlines()
    assert len(flines) == 4 and all(len(l.split("\t")) == 9 and all(c.strip() for c in l.split("\t")) for l in flines)
    print("[OK] frames.tsv verified (3 frames x 9 populated columns, zero empty cells)")

    rep = json.loads((HERE / "replay.json").read_text(encoding="utf-8"))
    u, w = rep["units"], rep["words"]
    assert u["exact"] == 139 and u["marked"] == 0 and u["silent"] == 0 and u["dropped"] == 0 and u["unread"] == 0
    assert w["exact"] == 26 and w["marked"] == 0 and w["counted"] == 26 and w["unread"] == 0
    print("[OK] replay.json verified (139/139 exact chars, 26/26 exact words, 0 silent/dropped/unread)")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["outcome"]["class"] == "read" and prof["outcome"]["fraction_read"] == 1.0
    assert prof["outcome"]["texts"][0]["holes"] == 0 and prof["outcome"]["texts"][0]["read_share"] == 1.0
    print("[OK] profile.json verified (class=read, fraction_read=1.0, holes=0)")

    # 5. Verify frozen holdout manifests v1 and v2
    vdir = HERE / "verification"
    for mname in ("MANIFEST_v1.sha256", "MANIFEST_v2.sha256"):
        for ln in (vdir / mname).read_text(encoding="utf-8").splitlines():
            if not ln.strip() or ln.startswith("#"):
                continue
            digest, fname = ln.split(None, 1)
            fp = vdir / fname.strip()
            assert fp.is_file(), f"Missing frozen holdout file: {fname}"
            assert sha256_lf(fp) == digest, f"Holdout manifest mismatch for {fname}"
    res2 = json.loads((vdir / "RESULT_v2.json").read_text(encoding="utf-8"))
    assert res2["score"] == 0.5152 and res2["z"] == 4.02
    print(f"[OK] Frozen holdout manifests v1 & v2 verified (v2 lex={res2['score']}, z={res2['z']}, p={res2['p_empirical']})")
    print("ALL VERIFY_5510 CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
