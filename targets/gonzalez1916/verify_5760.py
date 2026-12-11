#!/usr/bin/env python3
"""Standalone self-contained verifier for gonzalez1916 (#5760, FAPECFT inv. 79, fols. 37-39).
Windows CRLF-tolerant: normalizes \r\n -> \n on all text reads and SHA-256 checks so
Windows core.autocrlf=true checkouts pass cleanly.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
EXCLUDED = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
TEXT_EXTS = {".py", ".json", ".md", ".txt", ".tsv", ".sha256"}
FORBIDDEN_EXTS = {".pyc", ".pyo", ".png", ".jpg", ".jpeg"}


def read_text_lf(p: Path) -> str:
    return p.read_bytes().replace(b"\r\n", b"\n").decode("utf-8")


def sha256_lf(p: Path) -> str:
    raw = p.read_bytes()
    if p.suffix.lower() in TEXT_EXTS:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    # 1. Hygiene check: zero __pycache__, bytecode, or binary images in bundle
    bad_files = []
    for fp in HERE.rglob("*"):
        if fp.is_dir() and fp.name == "__pycache__":
            bad_files.append(str(fp.relative_to(HERE)))
        elif fp.is_file() and fp.suffix.lower() in FORBIDDEN_EXTS:
            bad_files.append(str(fp.relative_to(HERE)))
    assert not bad_files, f"Forbidden files/dirs in bundle: {bad_files}"
    print("[OK] Bundle hygiene verified (0 __pycache__, 0 bytecode, 0 images)")

    # 2. Prose dash check: zero Unicode em/en-dashes
    for fname in ("NOTES.md", "reading.md", "translation.md", "profile.json"):
        txt = read_text_lf(HERE / fname)
        assert "\u2014" not in txt and "\u2013" not in txt, f"Unicode em/en-dash found in {fname}"
    print("[OK] Zero Unicode em/en-dashes in bundle prose")

    # 3. Verify SHA256SUMS.txt (LF-normalized, strictly excluding NOTES.md, profile.json, SHA256SUMS.txt)
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    listed = set()
    for ln in read_text_lf(sums_path).splitlines():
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

    # 4. Verify mechanical decryption parity (LF-normalized)
    key = {}
    for ln in read_text_lf(HERE / "key.tsv").splitlines():
        if ln.strip() and not ln.startswith("#"):
            c, v = ln.split("\t")[:2]
            key[c.strip()] = v.strip()
    assert len(key) == 99, f"Expected 99 key entries, got {len(key)}"

    trans = read_text_lf(HERE / "transcription.txt")
    out_lines = []
    toks_all = []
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
                toks = re.findall(r"\b\d{2}\b", part)
                if toks:
                    toks_all.extend(toks)
                    rebuilt.append("".join(key[t] for t in toks))
        out_lines.append(" ".join(rebuilt))
    rebuilt_dec = "\n".join(out_lines) + "\n"
    actual_dec = read_text_lf(HERE / "decryption.txt")
    assert rebuilt_dec == actual_dec, "Mechanical decryption mismatch!"
    assert len(toks_all) == 186 and len(set(toks_all)) == 54
    print(f"[OK] Mechanical decryption 100% parity ({len(toks_all)} tokens, {len(set(toks_all))} distinct types)")

    # 5. Verify frames.tsv, replay.json, and profile.json
    flines = read_text_lf(HERE / "frames.tsv").splitlines()
    assert len(flines) == 4 and all(len(l.split("\t")) == 9 and all(c.strip() for c in l.split("\t")) for l in flines)
    print("[OK] frames.tsv verified (3 frames x 9 populated columns, zero empty cells)")

    rep = json.loads(read_text_lf(HERE / "replay.json"))
    u, w = rep["units"], rep["words"]
    assert u["exact"] == 172 and u["marked"] == 14 and u["silent"] == 0 and u["dropped"] == 0 and u["unread"] == 0
    assert w["exact"] == 17 and w["marked"] == 13 and w["counted"] == 30 and w["unread"] == 0
    print("[OK] replay.json verified (units: 172 exact, 14 marked, 0 silent/dropped/unread; words: 30/30 read)")

    prof = json.loads(read_text_lf(HERE / "profile.json"))
    assert prof["outcome"]["class"] == "read" and prof["outcome"]["fraction_read"] == 1.0
    assert prof["outcome"]["texts"][0]["holes"] == 0 and prof["outcome"]["texts"][0]["read_share"] == 1.0
    assert "reading_review" not in prof["outcome"]["texts"][0]
    print("[OK] profile.json verified (class=read, fraction_read=1.0, holes=0, no reading_review)")

    # 6. Verify frozen holdout manifest & RESULT_v1.json
    vdir = HERE / "verification"
    for ln in read_text_lf(vdir / "MANIFEST_v1.sha256").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        digest, fname = ln.split(None, 1)
        fp = vdir / fname.strip()
        assert fp.is_file(), f"Missing frozen holdout file: {fname}"
        assert sha256_lf(fp) == digest, f"Holdout manifest mismatch for {fname}"
    res = json.loads(read_text_lf(vdir / "RESULT_v1.json"))
    assert res["verdict"] == "VALIDATED" and res["score"] == 0.76 and res["z"] == 7.78
    print(f"[OK] Holdout verified: {res['verdict']} (lex={res['score']}, z={res['z']}, p={res['p_empirical']})")
    print("ALL VERIFY_5760 CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
