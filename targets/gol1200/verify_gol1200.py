#!/usr/bin/env python3
"""Standalone Zero-Dependency Integrity & Reproducibility Verifier for Catalogue #3912 (`gol1200`).

Usage:
  python verify_gol1200.py              # CRLF-safe verification (passes on LF and Windows CRLF checkouts)
  python verify_gol1200.py --strict-lf  # also enforce strict Unix LF on all text files
  python verify_gol1200.py --regen-sums # regenerate SHA256SUMS.txt (strictly excluding NOTES.md, profile.json, SHA256SUMS.txt)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
FORBIDDEN_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".pdf"}
FORBIDDEN_CODENAMES = ("gemini-2", "gemini-3", "gemini-4", "claude-3", "claude-4", "gpt-4", "gpt-5", "sonnet", "claude-opus", "haiku", "neon")
LIVING = {"NOTES.md", "profile.json"}


def norm_hash(path: Path) -> str:
    raw = path.read_bytes()
    if path.suffix.lower() in TEXT_EXTS:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def list_bundle_files() -> list[str]:
    return sorted(
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts
    )


def regen_sums() -> None:
    lines = []
    for rel in list_bundle_files():
        if rel in LIVING:
            continue
        lines.append(f"{norm_hash(HERE / rel)}  {rel}")
    (HERE / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"[verify_gol1200] Regenerated SHA256SUMS.txt ({len(lines)} files; excluded NOTES.md, profile.json, SHA256SUMS.txt).")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict-lf", action="store_true", help="Fail if any text file contains CRLF")
    ap.add_argument("--regen-sums", action="store_true", help="Regenerate SHA256SUMS.txt and exit")
    args = ap.parse_args()

    if args.regen_sums:
        regen_sums()
        return 0

    print(f"[verify_gol1200] Verifying target bundle in {HERE.name} (strict_lf={args.strict_lf}) ...")
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    raw_sums = sums_path.read_bytes()
    assert not raw_sums.startswith(b"\xef\xbb\xbf"), "UTF-8 BOM in SHA256SUMS.txt"
    if args.strict_lf:
        assert b"\r\n" not in raw_sums, "CRLF in SHA256SUMS.txt"

    expected: dict[str, str] = {}
    for ln in sums_path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            h, rel = ln.split("  ", 1)
            assert rel not in LIVING and rel != "SHA256SUMS.txt", f"Living/meta file must not be in SHA256SUMS.txt: {rel}"
            expected[rel] = h

    actual = list_bundle_files()
    for rel in actual:
        p = HERE / rel
        assert p.suffix.lower() not in FORBIDDEN_EXTS, f"Forbidden media/PDF inside bundle: {rel}"
        raw = p.read_bytes()
        if p.suffix.lower() in TEXT_EXTS:
            assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM in {rel}"
            if args.strict_lf:
                assert b"\r\n" not in raw, f"CRLF in {rel}"
            txt = raw.decode("utf-8")
            assert "\u2014" not in txt and "\u2013" not in txt, f"Unicode em/en-dash in {rel}"
            if p.name != "verify_gol1200.py":
                assert not re.search(r"[A-Za-z]:\\|/Users/|/home/", txt), f"Local path in {rel}"
                low = txt.lower()
                for bad in FORBIDDEN_CODENAMES:
                    assert not re.search(r"\b" + re.escape(bad) + r"\b", low), f"Forbidden codename {bad!r} in {rel}"
        if rel in LIVING:
            continue
        assert rel in expected, f"Unlisted file: {rel}"
        assert norm_hash(p) == expected[rel], f"SHA-256 mismatch: {rel}"

    missing = sorted(set(expected) - set(actual))
    assert not missing, f"Missing files: {missing}"
    print(f"  [PASS] SHA256SUMS.txt, 0 BOM, 0 em/en-dashes, 0 media, 0 local paths, 0 codenames across {len(actual)} files.")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert prof["target"] == "gol1200", f"Unexpected target: {prof.get('target')}"
    assert prof["documents"][0]["id"] == "3912", f"Unexpected doc id: {prof['documents'][0].get('id')}"
    assert prof["documents"][0]["length"]["tokens"] == 61
    assert prof["documents"][0]["length"]["distinct"] == 14
    assert prof["documents"][0]["length"]["unit"] == "letters"
    # Verify key.tsv rune counts match Counter(SEQ_OLSEN) and sum to 61
    t_lines = [ln.strip() for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    t_seq = "".join(ch for ch in "".join(t_lines) if ch.isalpha())
    import collections
    k_counts = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if ln.strip():
            cols = ln.split("\t")
            if len(cols[0]) == 1 and cols[0].isalpha():
                k_counts[cols[0]] = int(cols[3])
    assert k_counts == dict(collections.Counter(t_seq)) and sum(k_counts.values()) == 61, f"key.tsv count mismatch: {k_counts}"
    assert (HERE / "siblings_gol_runes.tsv").is_file(), "Missing siblings_gol_runes.tsv"
    assert (HERE / "corpus_manifest.tsv").is_file(), "Missing corpus_manifest.tsv"
    assert "corpus_manifest.tsv" in expected, "corpus_manifest.tsv missing from SHA256SUMS.txt"
    man_lines = (HERE / "corpus_manifest.tsv").read_text(encoding="utf-8").splitlines()[1:]
    man_rows = [ln.split("\t") for ln in man_lines if ln.strip()]
    assert len(man_rows) == 23, f"Expected 23 manifest rows, got {len(man_rows)}"
    for r in man_rows:
        assert len(r) == 9 and all(c.strip() != "" for c in r), f"Blank cell in corpus_manifest.tsv: {r}"
        assert r[4] == "200", f"Non-200 http_status in corpus_manifest.tsv: {r}"
        assert int(r[5]) > int(r[6]) * 3, f"raw_bytes <= 3 * cleaned_lexical_words: {r}"
        assert len(r[8]) == 64, f"Bad sha256 length in corpus_manifest.tsv: {r}"
    tot_w = sum(int(r[6]) for r in man_rows)
    nid_w = sum(int(r[6]) for r in man_rows if r[0].startswith("nidaros_"))
    for living_fn in ("NOTES.md", "profile.json"):
        ltxt = (HERE / living_fn).read_text(encoding="utf-8")
        assert f"{tot_w:,}" in ltxt, f"Total words {tot_w:,} missing from {living_fn}!"
        assert f"{nid_w:,}" in ltxt, f"Nidaros words {nid_w:,} missing from {living_fn}!"
        assert "23-corpus" in ltxt and "23 public" in ltxt, f"Missing 23-corpus / 23 public in {living_fn}!"
        for bad in (
            "21-corpus", "21 public", "21 corpora", "24-corpus", "24 public", "24 corpora",
            "stage03_full_search.py", "stage03_full_results.json", "stage03_corpus_manifest.tsv",
            "stage04_nidaros_results.json", "option_b_full_sweep.py", "option_b_collocation_beam.py",
            "option_b_crypto_models.py", "option_b_results.json", "option_b_discovery_report.md",
            "option_c_unexplored_avenues.py", "option_c_results.json", "option_c_report.md",
            "option_h_niyr_parallels_and_panorama.py", "option_h_results.json", "option_h_report.md",
            "option_i_schoolroom_and_autopsy.py", "option_i_results.json", "option_i_report.md",
        ):
            assert bad not in ltxt, f"Stale/uncommitted token {bad!r} cited in {living_fn}!"
    print(f"  [PASS] profile.json, siblings, corpus_manifest.tsv (23 rows, 0 blanks, {tot_w:,} total / {nid_w:,} Nidaros words matched), 0 drift/uncommitted refs, and token counts (61 / 14) verified.")

    rc = subprocess.run([sys.executable, str(HERE / "reproduce_controls.py"), "--verify"], capture_output=True, text=True, encoding="utf-8")
    assert rc.returncode == 0, f"reproduce_controls.py --verify failed: {rc.stderr}"
    print(f"  [PASS] {rc.stdout.strip()}")
    print("ALL CHECKS PASSED (rc = 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
