#!/usr/bin/env python3
"""Pure-stdlib, CRLF-safe verifier for ronquillo1645 (#6184). Keeps NOTES.md and profile.json unlocked."""
import argparse
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
UNLOCKED = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}


def sha256_lf(path: pathlib.Path) -> str:
    data = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def iter_locked_files():
    out = []
    for p in sorted(HERE.rglob("*")):
        if p.is_file():
            rel = p.relative_to(HERE).as_posix()
            if rel in UNLOCKED or "__pycache__" in rel or rel.endswith(".pyc"):
                continue
            out.append((rel, p))
    return out


def regen_sums():
    lines = [f"{sha256_lf(p)}  {rel}" for rel, p in iter_locked_files()]
    (HERE / "SHA256SUMS.txt").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(f"Wrote SHA256SUMS.txt ({len(lines)} locked files; NOTES.md and profile.json excluded).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--regen-sums", action="store_true")
    args = ap.parse_args()
    if args.regen_sums:
        regen_sums()
        return

    # 1. Verify SHA256SUMS.txt (CRLF-safe)
    sums_p = HERE / "SHA256SUMS.txt"
    assert sums_p.exists(), "Missing SHA256SUMS.txt"
    expected = {}
    for ln in sums_p.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        h, rel = ln.split("  ", 1)
        assert rel not in UNLOCKED, f"Unlocked file must not be in SHA256SUMS.txt: {rel}"
        expected[rel] = h
    for rel, h in expected.items():
        p = HERE / rel
        assert p.exists(), f"Missing locked file: {rel}"
        got = sha256_lf(p)
        assert got == h, f"SHA-256 mismatch on {rel}: {got} != {h}"

    # 2. Verify zero BOM and zero em/en-dashes in locked data files (skip UNLOCKED so maintainer edits never trip)
    for p in sorted(HERE.rglob("*")):
        if p.is_file() and p.suffix in (".md", ".txt", ".tsv", ".json", ".py") and "__pycache__" not in p.as_posix():
            if p.relative_to(HERE).as_posix() in UNLOCKED:
                continue
            raw = p.read_bytes()
            assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {p}"
            txt = raw.decode("utf-8")
            assert "\u2014" not in txt and "\u2013" not in txt, f"Em/en-dash found in {p}"

    # 3. Verify per-doc cipher-group length parity (profile.json == transcriptions/6184.txt == validation.tsv)
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    doc = prof["documents"][0]
    tx = (HERE / doc["length"]["file"]).read_text(encoding="utf-8")
    toks = []
    for ln in tx.splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        for part in re.split(r"\{[^}]*\}", ln):
            toks.extend(t for t in part.split() if t)
    assert len(toks) == doc["length"]["tokens"], f"Token count mismatch: {len(toks)} != {doc['length']['tokens']}"
    assert len(set(toks)) == doc["length"]["distinct"], f"Distinct count mismatch: {len(set(toks))} != {doc['length']['distinct']}"

    val_lines = [ln for ln in (HERE / "validation.tsv").read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert len(val_lines) == len(toks), f"validation.tsv length {len(val_lines)} != {len(toks)}"

    # 4. Verify replay.json == validation.tsv unit parity
    rj = json.loads((HERE / "replay.json").read_text(encoding="utf-8"))
    total_units = rj["units"]["counted"] + rj["units"]["no-value"]
    assert total_units == len(val_lines), f"replay.json units {total_units} != validation.tsv {len(val_lines)}"
    assert rj["words"]["silent"] == 0 and rj["words"]["dropped"] == 0, "Unmarked/dropped diffs in replay.json"
    assert rj["words"]["unread"] == 0 and rj["units"]["unread"] == 0, "Unread tokens in replay.json"
    assert rj["words"]["marked"] == 0, f"Expected 0 marked repairs, got {rj['words']['marked']}"

    rd_m = (HERE / "readings" / "6184.md").read_text(encoding="utf-8")
    tr_m = (HERE / "translations" / "6184.md").read_text(encoding="utf-8").split("## Translation", 1)[1]
    rd_holes = re.findall(r"\[[^\]]+\]", " ".join(re.findall(r"⟦(.*?)⟧", rd_m, flags=re.S)))
    tr_holes = re.findall(r"\[[^\]]+\]", tr_m)
    assert len(rd_holes) == len(tr_holes), f"Hole parity mismatch: {len(rd_holes)} != {len(tr_holes)}"

    print(f"OK: ronquillo1645 verified ({len(expected)} locked files, {len(toks)} tokens, {len(set(toks))} distinct, replay==validation parity).")


if __name__ == "__main__":
    main()
