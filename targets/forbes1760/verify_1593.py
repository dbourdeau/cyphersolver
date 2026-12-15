#!/usr/bin/env python3
"""Standalone Zero-Dependency Reproducibility & Integrity Verifier for Catalogue No. 1593 (`forbes1760`)."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
IMAGE_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}
UNLOCKED_FILES = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
PUNCT = {".", ",", ":", ";", "!", "?", "[torn]", "[blot]", "[symbol]"}
ALLOWED_1CHAR_SURE = {"w", "z", "o", "u", "i", "a", "y"}


def is_cipher_tok(tok: str) -> bool:
    if tok in ("|",) or tok in PUNCT:
        return False
    if (tok.startswith("{") and tok.endswith("}")) or (tok.startswith("[") and tok.endswith("]")):
        return False
    return True


def cipher_words_from_tx(lines: list[str]) -> list[list[str]]:
    words: list[list[str]] = []
    for ln in lines:
        cur: list[str] = []
        for t in ln.split()[1:]:
            if is_cipher_tok(t):
                cur.append(t)
            else:
                if cur:
                    words.append(cur)
                    cur = []
        if cur:
            words.append(cur)
    return words


def extract_bracketed_cipher_words(md_path: Path) -> list[str]:
    text = md_path.read_text(encoding="utf-8")
    m = re.search(r"^## Reading\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    assert m, f"Missing ## Reading section in {md_path.name}"
    raw_items = re.findall(r"⟦([^⟧]+)⟧", m.group(1))
    cleaned = []
    for item in raw_items:
        if item.startswith("[?") and item.endswith("]"):
            cleaned.append(item[2:-1])
        else:
            cleaned.append(item)
    return cleaned


def load_key(path: Path) -> dict[str, tuple[str, str, int]]:
    rows = {}
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        if ln.strip():
            c, v, st, cnt = ln.split("\t")
            rows[c] = (v, st, int(cnt))
    return rows


def check_word_audit(name: str, tx_words: list[list[str]], key_rows: dict[str, tuple[str, str, int]], wa_path: Path, lex: set[str], strict_read_path: Path | None = None) -> None:
    dec_words = ["".join(key_rows[t.lower()][0] for t in w) for w in tx_words]
    if strict_read_path is not None:
        r_words = extract_bracketed_cipher_words(strict_read_path)
        assert dec_words == r_words, f"{strict_read_path.name} ⟦...⟧ stream departs from deterministic decode!"
    wa_rows = [ln.split("\t") for ln in wa_path.read_text(encoding="utf-8").splitlines()[1:] if ln.strip()]
    assert len(wa_rows) == len(dec_words), f"{wa_path.name} row count mismatch"
    sure_n = hole_n = 0
    for (lid, widx, _raw, dec_w, status, _note), exp_w in zip(wa_rows, dec_words):
        assert dec_w == exp_w, f"Mismatch in {wa_path.name} at {lid} w{widx}: {dec_w} != {exp_w}"
        if status == "sure":
            sure_n += 1
            assert "?" not in dec_w and dec_w in lex, f"Sure word {dec_w} not in lexicon"
            if len(dec_w) == 1:
                assert dec_w in ALLOWED_1CHAR_SURE, f"Disallowed 1-char sure word: {dec_w}"
        else:
            assert status == "hole"
            hole_n += 1
    print(f"  [PASS] {name}: {wa_path.name}: {sure_n}/{sure_n+hole_n} ({sure_n/(sure_n+hole_n):.3f}).")


def main() -> int:
    print(f"[verify_1593] Verifying target bundle in {HERE.name} ...")
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    assert b"\r\n" not in sums_path.read_bytes(), "CRLF in SHA256SUMS.txt"

    expected = {}
    for ln in sums_path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            h, rel = ln.split("  ", 1)
            assert rel not in {"NOTES.md", "profile.json"}, f"Unlocked file listed in SHA256SUMS.txt: {rel}"
            expected[rel] = h

    actual_all = sorted(
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    )
    actual_locked = []
    for rel in actual_all:
        p = HERE / rel
        if p.suffix.lower() in IMAGE_EXTS:
            assert rel.startswith("reports/audit_crops/"), f"Forbidden image outside reports/audit_crops/: {rel}"
        raw = p.read_bytes()
        if p.suffix.lower() in TEXT_EXTS:
            assert b"\r\n" not in raw, f"CRLF in {rel}"
        if rel not in UNLOCKED_FILES:
            actual_locked.append(rel)
            assert rel in expected, f"Unlisted file: {rel}"
            assert hashlib.sha256(raw).hexdigest() == expected[rel], f"SHA-256 mismatch: {rel}"
    assert not (set(expected) - set(actual_locked)), f"Missing files: {sorted(set(expected) - set(actual_locked))}"
    print(f"  [PASS] SHA256SUMS.txt & Unix LF verified across {len(actual_locked)} locked files (NOTES.md & profile.json unlocked, 0 CRLF).")

    # Primary Human Edition: transcription_human.txt <-> key.tsv <-> SIGN-MAP.tsv
    txh_lines = [ln.strip() for ln in (HERE / "transcription_human.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    wh = cipher_words_from_tx(txh_lines)
    counts_h: dict[str, int] = {}
    for w in wh:
        for t in w:
            counts_h[t.lower()] = counts_h.get(t.lower(), 0) + 1
    key_h = load_key(HERE / "key.tsv")
    sm_rows = {}
    for ln in (HERE / "SIGN-MAP.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if ln.strip():
            c, v, st, cnt, _note = ln.split("\t", 4)
            sm_rows[c] = (v, st, int(cnt))
    assert set(counts_h) == set(key_h) == set(sm_rows), "Human transcription / key.tsv / SIGN-MAP.tsv type mismatch"
    for c, n in counts_h.items():
        assert key_h[c][2] == n and sm_rows[c][2] == n and key_h[c][:2] == sm_rows[c][:2]
    print(f"  [PASS] Exact 1-for-1 agreement: transcription_human.txt ({sum(counts_h.values())} tokens, {len(counts_h)} types) == key.tsv == SIGN-MAP.tsv.")

    # Verify zero-polyphony replay.json
    rep = json.loads((HERE / "replay.json").read_text(encoding="utf-8"))
    assert rep["words"]["silent"] == 0 and rep["words"]["dropped"] == 0, f"Replay silent/dropped nonzero: {rep['words']}"
    assert rep["declared_polyphony"] == {}, f"Non-empty POLYPHONY: {rep['declared_polyphony']}"
    print(f"  [PASS] replay.json verified: 0 silent, 0 dropped, 0 polyphony (exact={rep['words']['exact']}/{rep['words']['counted']}).")

    # Blind v1 & AI zero-insertion v2 audit trails
    tx1_lines = [ln.strip() for ln in (HERE / "transcription_v1.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    tx2_lines = [ln.strip() for ln in (HERE / "transcription_v2.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    w1 = cipher_words_from_tx(tx1_lines)
    w2 = cipher_words_from_tx(tx2_lines)
    assert len(w1) == len(w2)
    for i, (a, b) in enumerate(zip(w1, w2), 1):
        assert len(a) == len(b), f"Zero-insertion violation at word {i}: len(v1)={len(a)} != len(v2)={len(b)}"
    counts_1: dict[str, int] = {}
    for w in w1:
        for t in w:
            counts_1[t.lower()] = counts_1.get(t.lower(), 0) + 1
    key_v1 = load_key(HERE / "key_v1.tsv")
    assert set(counts_1) == set(key_v1)
    for c, n in counts_1.items():
        assert key_v1[c][2] == n
    print(f"  [PASS] Blind v1 ({sum(counts_1.values())} tokens, {len(counts_1)} types) == key_v1.tsv, and v2 zero-insertion ({sum(len(w) for w in w2)} == {sum(len(w) for w in w1)}).")

    lex = set((HERE / "audit_lexicon_pl1760.txt").read_text(encoding="utf-8").splitlines())
    check_word_audit("Human Edition", wh, key_h, HERE / "word_audit.tsv", lex)
    check_word_audit("Blind v1", w1, key_v1, HERE / "word_audit_v1.tsv", lex, strict_read_path=HERE / "reading_v1.md")
    check_word_audit("AI Zero-Ins v2", w2, key_v1, HERE / "word_audit_v2.tsv", lex, strict_read_path=HERE / "reading_v2.md")

    res = json.loads((HERE / "verification" / "RESULT_v1.json").read_text(encoding="utf-8"))
    assert res["verdict"] == "VALIDATED" and res["controls"]["at_or_above_real"] == 0
    print(f"  [PASS] verification/RESULT_v1.json verified: score={res['score']:.4f}, z={res['z']:.2f}, VALIDATED.")
    print("ALL CHECKS PASSED (rc = 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
