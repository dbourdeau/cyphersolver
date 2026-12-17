#!/usr/bin/env python3
"""Standalone self-verification script for dorotheum1903 (#7159) Round-33 bundle.
Does not lock maintainer-edited fields in NOTES.md or profile.json."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
TEXT_EXTS = {".py", ".json", ".md", ".txt", ".tsv", ".sha256"}
EXCLUDE_SUMS = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}


def sha256_lf(p: pathlib.Path) -> str:
    raw = p.read_bytes()
    if p.suffix.lower() in TEXT_EXTS:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    # 1. Hygiene, zero local paths, and zero em/en-dashes in reading.md / translation.md
    bad = [p for p in HERE.rglob("*") if "__pycache__" in p.parts or p.suffix.lower() in {".pyc", ".png", ".jpg", ".jpeg"}]
    assert not bad, f"Bundle hygiene violation: {bad}"
    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix.lower() in TEXT_EXTS and p.name != "verify_7159.py":
            txt = p.read_text(encoding="utf-8", errors="replace")
            assert not re.search(r"[A-Za-z]:\\|/Users/", txt), f"Local path leaked in {p.name}"
    print("[OK] Bundle hygiene & zero-local-path check verified (0 __pycache__, 0 bytecode, 0 images)")

    for fn in ("reading.md", "translation.md"):
        txt = (HERE / fn).read_text(encoding="utf-8")
        assert "\u2014" not in txt and "\u2013" not in txt, f"Em/en-dash found in {fn}"
    print("[OK] Zero Unicode em/en-dashes in reading.md and translation.md (NOTES.md unlocked for maintainers)")

    # 2. SHA256SUMS.txt completeness and LF-normalized parity
    sums_lines = [ln.strip() for ln in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines() if ln.strip()]
    seen = set()
    for ln in sums_lines:
        h, rel = ln.split(None, 1)
        assert rel not in EXCLUDE_SUMS, f"Excluded file in SHA256SUMS.txt: {rel}"
        fp = HERE / rel
        assert fp.is_file(), f"Missing file in SHA256SUMS.txt: {rel}"
        assert sha256_lf(fp) == h, f"Hash mismatch for {rel}"
        seen.add(rel)
    expected_files = {
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.relative_to(HERE).as_posix() not in EXCLUDE_SUMS and "__pycache__" not in p.parts
    }
    assert seen == expected_files, f"SHA256SUMS mismatch: extra={seen - expected_files}, missing={expected_files - seen}"
    print(f"[OK] SHA256SUMS.txt verified ({len(seen)} files; NOTES.md/profile.json/SHA256SUMS.txt excluded)")

    # 3. Strict cross-file token & string synchronization
    key = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if ln.strip() and not ln.startswith("#"):
            c, v = ln.split("\t")[:2]
            key[c.strip()] = v.strip()

    trans_txt = (HERE / "transcription.txt").read_text(encoding="utf-8")
    toks = []
    for ln in trans_txt.splitlines():
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        s = re.sub(r"\{[^}]*\}", " ", s)
        for t in s.split():
            if t != "-":
                assert t in key, f"Unmapped token: {t}"
                toks.append(t)
    n_toks, n_distinct = len(toks), len(set(toks))

    for fn in ("transcription.txt", "validation.tsv"):
        for ln in (HERE / fn).read_text(encoding="utf-8").splitlines():
            if ln.startswith("#"):
                m = re.search(r"(\d+)\s+cipher tokens", ln)
                if m:
                    assert int(m.group(1)) == n_toks, f"{fn} header says {m.group(1)} tokens, parsed {n_toks}"

    val_rows = [ln for ln in (HERE / "validation.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    assert len(val_rows) == n_toks, f"validation.tsv has {len(val_rows)} rows, expected {n_toks}"

    # Check only immutable structural fields in profile.json (leave outcome.* unlocked for maintainers)
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["schema_version"] == 1 and prof["target"] == "dorotheum1903"
    assert prof["documents"][0]["length"]["tokens"] == n_toks
    assert prof["documents"][0]["length"]["distinct"] == n_distinct

    rep = json.loads((HERE / "replay.json").read_text(encoding="utf-8"))
    assert rep["units"]["counted"] == n_toks
    assert rep["units"].get("silent", 0) == 0 and rep["units"].get("dropped", 0) == 0

    tsv_lines = [ln for ln in (HERE / "replay.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    tsv_hdr = tsv_lines[0].split("\t")
    c_idx = tsv_hdr.index("cipher")
    k_idx = tsv_hdr.index("key_output")
    tok_stream = " ".join(toks)
    dec_stream = "".join(key[t] for t in toks)
    for ln in tsv_lines[1:]:
        cols = ln.split("\t")
        assert cols[c_idx] in tok_stream, f"replay.tsv cipher not in transcription.txt: {cols[c_idx]}"
        assert cols[k_idx] in dec_stream, f"replay.tsv key_output not in mechanical decode: {cols[k_idx]}"
        assert "".join(key[t] for t in cols[c_idx].split()) == cols[k_idx], f"replay.tsv key_output mismatch: {cols}"
    print(f"[OK] Cross-file token & string sync verified ({n_toks} tokens, {n_distinct} distinct)")

    # 4. frames.tsv
    flines = [ln for ln in (HERE / "frames.tsv").read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert len(flines) == 3
    for ln in flines:
        cols = ln.split("\t")
        assert len(cols) == 9 and all(c.strip() for c in cols)
    print("[OK] frames.tsv verified (2 frames x 9 populated columns, zero empty cells)")

    # 5. Cipher-word parity & explicit Holdout verdict check
    spec = importlib.util.spec_from_file_location("replay_mod", str(HERE / "replay.py"))
    rep_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rep_mod)
    mech_words = len(rep_mod.mechanical()[0][1])
    assert mech_words == 21 == rep["words"]["counted"]
    print(f"[OK] Cipher-word parity verified ({mech_words} words across replay.py and replay.json)")

    ver_dir = HERE / "verification"
    ver_files = sorted(p.name for p in ver_dir.iterdir() if p.is_file())
    assert len(ver_files) == 14, f"Expected 14 files in verification/, got {len(ver_files)}"
    res = json.loads((ver_dir / "RESULT_v1.json").read_text(encoding="utf-8"))
    print(f"[INFO] Holdout RESULT_v1.json: score={res['score']}, controls.best={res['controls']['best']}, bar={res['criterion']['bar']}, z={res['z']}, p={res['p_empirical']}, verdict={res['verdict']}")
    assert res["dry_run"] is False and res["controls"]["n"] == 9999 and res["controls"]["at_or_above_real"] == 0
    assert res["verdict"] == "VALIDATED", f"Holdout NOT VALIDATED: {res['verdict']}"
    print("[OK] Holdout verified: VALIDATED (14/14 verification/ files present)")
    print("ALL VERIFY_7159 CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
