#!/usr/bin/env python3
"""Standalone Zero-Dependency Reproducibility & Integrity Verifier for Catalogue No. 2647 (mabeyn1901).
Verifies:
  1. SHA256SUMS.txt, Unix LF, UTF-8 without BOM, 0 images, 0 internal AI codenames.
  2. All 16 immutable frozen files (12 Stage-04 + 4 frozen v1 baseline) byte-for-byte untouched.
  3. Strict zero-insertion 591 == 591 == 591 parity across transcription_v1.txt, transcription_v2.txt, transcription_human.txt (0 zeros in v2 & human).
  4. Human Base-9 Class-A primary: transcription_human.txt <-> key.tsv == SIGN-MAP.tsv <-> decode_human.txt == reading.md <-> word_audit.tsv.
  5. AI Stage-08 Base-9 v2: transcription_v2.txt <-> key_v2.tsv <-> decode_v2.txt == reading_v2.md <-> word_audit_v2.tsv.
  6. Frozen Stage-04 v1: transcription_v1.txt <-> key_v1.tsv <-> unedited_decode.txt == reading_v1.md <-> word_audit_v1.tsv.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
IMAGE_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}
FORBIDDEN_AI_RE = re.compile(r"\b(antigravity|neon|flash_lite|claude|opus|sonnet|gpt-4|gpt-5|chatgpt)\b", re.I)
IMMUTABLE_16 = {
    "transcription_v1.txt": "91da5c2c92ddfd1982ac5a593bca3e0782494329c2433a158236d0b843b886d8",
    "PRE_HOLDOUT_SHA256SUMS.txt": "f04a3463679344677364413cf7f0fad82109e25cf138a62822a5e73800f99143",
    "PRE_HOLDOUT_SHA256SUMS.txt.tsq": "a9bcaaa9c8ef2180d6c79ffdf1d7697b91d3c10a0a5d37e04131e8fee2bc50fe",
    "PRE_HOLDOUT_SHA256SUMS.txt.tsr": "a8e78f55cb4d57f8803107616fb52d57a82648e0dcd76c50bb756fb4446ee177",
    "verification/holdout_v1.txt": "beb8432c61fb00b7a58b05924e9056b94c961da8dd7cb829387a6f06bd6185d4",
    "verification/key_v1.tsv": "c6976aad1e2677c650b446152ccac92178d77a36a8bc2ba8476f463d5dbf8ae0",
    "verification/MANIFEST_v1.sha256": "41cbc11205be57200130877af92aee7d8312c05a0857a2751793faa7fc67cfbc",
    "verification/MANIFEST_v1.sha256.tsq": "3768e75255fb6f4af828dea67c17bf208909e1e0b2689f15c7a4add08f2133a4",
    "verification/MANIFEST_v1.sha256.tsr": "f31510c787c93f1adbff74992ccf0486b6bcd6f31761e3ccaee105f911944453",
    "verification/PROTOCOL_v1.json": "9bb5e8c8962ba4e2f59456297daa7d27d0fa83b32089e14bb471f23406577357",
    "verification/reference_v1.txt": "861899b4afc80b6118972581cd617b6751024583c7f735bbed681ed83129b3a1",
    "verification/RESULT_v1.json": "3542b54cfbbe9216d3e67323299de41429c787cb7cca1f6b6aa10e1e67f77b20",
    "key_v1.tsv": "9f59ea04b24478fb5da943420c66239a64584ae576fd1774a5c651ff8f468ff7",
    "unedited_decode.txt": "abea5dba1b9b78b84f0294a8ab54769fbf70876fe2fc9e0e87ad17eb975ee5e3",
    "reading_v1.md": "569e44ebec70083357bd1ba0cd268be33c063f9271880017bede65239454230f",
    "word_audit_v1.tsv": "df40fde0cad913aeb31be69170babb9c4999169c09d4509101d27c7b77d5e79f"
}


def is_cipher_tok(tok: str) -> bool:
    return (tok.startswith("E1_") or tok.startswith("E2_")) and len(tok) == 8 and tok[3:].isdigit()


def check_edition(label: str, tx_file: str, key_file: str, dec_file: str, read_file: str, wa_file: str, signmap_file: str | None = None) -> None:
    key_map = {}
    for ln in (HERE / key_file).read_text(encoding="utf-8").splitlines():
        if ln.strip() and not ln.startswith("#") and not ln.startswith("code\t"):
            p = ln.split("\t")
            key_map[p[0]] = (p[1], p[4])
    if signmap_file:
        sm_map = {}
        for ln in (HERE / signmap_file).read_text(encoding="utf-8").splitlines()[1:]:
            if ln.strip():
                p = ln.split("\t")
                sm_map[p[0]] = (p[3], p[4])
        assert key_map == sm_map, f"{label}: {key_file} != {signmap_file}"

    tx_lines = [ln.strip() for ln in (HERE / tx_file).read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    dec_lines = [ln.strip() for ln in (HERE / dec_file).read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    read_lines = [ln.strip() for ln in (HERE / read_file).read_text(encoding="utf-8").splitlines() if ln.startswith("- **HPBK_")]
    wa_rows = [ln.split("\t") for ln in (HERE / wa_file).read_text(encoding="utf-8").splitlines()[1:] if ln.strip()]
    assert len(tx_lines) == len(dec_lines) == len(read_lines), f"{label}: line count mismatch"

    wa_idx = sure_n = hole_n = 0
    for tl, dl, rl in zip(tx_lines, dec_lines, read_lines):
        lid, rest = tl.split(" ", 1)
        toks = re.findall(r"\{[^}]+\}|\S+", rest)
        exp_dec, exp_read = [], []
        for t in toks:
            if t.startswith("{") and t.endswith("}"):
                exp_dec.append(t)
                exp_read.append(t[1:-1])
            elif is_cipher_tok(t):
                v, st = key_map.get(t, ("?", "open"))
                if st == "anchored" and v != "?":
                    exp_dec.append(v)
                    exp_read.append(f"⟦{v}⟧")
                    assert wa_rows[wa_idx][2] == t and wa_rows[wa_idx][3] == v and wa_rows[wa_idx][4] == "sure"
                    sure_n += 1
                else:
                    exp_dec.append(f"[?{t}]")
                    exp_read.append(f"⟦[?{t}]⟧")
                    assert wa_rows[wa_idx][2] == t and wa_rows[wa_idx][4] == "hole"
                    hole_n += 1
                wa_idx += 1
            else:
                exp_dec.append(t)
                exp_read.append(t)
        assert dl == f"{lid} " + " ".join(exp_dec), f"{label}: decode mismatch on {lid}"
        assert rl == f"- **{lid}:** " + " ".join(exp_read), f"{label}: reading mismatch on {lid}"
    assert wa_idx == len(wa_rows), f"{label}: word_audit row count mismatch"
    print(f"  [PASS] {label}: 100% deterministic ({sure_n}/{sure_n+hole_n} = {100.0*sure_n/(sure_n+hole_n):.1f}% sure, {hole_n} hole).")


def main() -> int:
    print(f"[verify_2647] Verifying target bundle in {HERE.name} ...")
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file() and b"\r\n" not in sums_path.read_bytes()
    expected = dict(ln.split("  ", 1)[::-1] for ln in sums_path.read_text(encoding="utf-8").splitlines() if ln.strip())
    actual = sorted(p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts)
    for rel in actual:
        p = HERE / rel
        assert p.suffix.lower() not in IMAGE_EXTS, f"Forbidden image: {rel}"
        raw = p.read_bytes()
        if p.suffix.lower() in TEXT_EXTS:
            assert b"\r\n" not in raw, f"CRLF in {rel}"
            assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM in {rel}"
            if p.name != "verify_2647.py":
                m = FORBIDDEN_AI_RE.search(raw.decode("utf-8"))
                assert m is None, f"Forbidden AI codename {m.group(0)!r} in {rel}"
        assert rel in expected and hashlib.sha256(raw).hexdigest() == expected[rel], f"SHA-256 mismatch: {rel}"
    assert set(expected) == set(actual), "SHA256SUMS.txt file set mismatch"
    print(f"  [PASS] SHA256SUMS.txt, Unix LF, UTF-8, 0 images, 0 AI codenames across {len(actual)} files.")

    for rel, exp in IMMUTABLE_16.items():
        assert hashlib.sha256((HERE / rel).read_bytes()).hexdigest() == exp, f"Frozen file altered: {rel}"
    print(f"  [PASS] All 16 frozen files (12 Stage-04 + 4 v1 baseline) byte-for-byte untouched.")

    # Strict 591 == 591 == 591 parity across v1, v2, human
    v1_l = [ln.strip() for ln in (HERE / "transcription_v1.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    v2_l = [ln.strip() for ln in (HERE / "transcription_v2.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    hu_l = [ln.strip() for ln in (HERE / "transcription_human.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    assert len(v1_l) == len(v2_l) == len(hu_l), "Line count mismatch across v1/v2/human"
    c = 0
    for l1, l2, lh in zip(v1_l, v2_l, hu_l):
        t1 = re.findall(r"\{[^}]+\}|\S+", l1.split(" ", 1)[1])
        t2 = re.findall(r"\{[^}]+\}|\S+", l2.split(" ", 1)[1])
        th = re.findall(r"\{[^}]+\}|\S+", lh.split(" ", 1)[1])
        assert len(t1) == len(t2) == len(th)
        for a, b, h in zip(t1, t2, th):
            assert is_cipher_tok(a) == is_cipher_tok(b) == is_cipher_tok(h)
            if is_cipher_tok(a):
                c += 1
                assert "0" not in b[3:] and "0" not in h[3:]
    assert c == 591, f"Expected 591 tokens, got {c}"
    print(f"  [PASS] Strict zero-insertion 591 == 591 == 591 parity across v1, v2, and human (0 zeros).")

    check_edition("Human Base-9 Class-A primary", "transcription_human.txt", "key.tsv", "decode_human.txt", "reading.md", "word_audit.tsv", "SIGN-MAP.tsv")
    check_edition("AI Stage-08 Base-9 v2", "transcription_v2.txt", "key_v2.tsv", "decode_v2.txt", "reading_v2.md", "word_audit_v2.tsv")
    check_edition("Frozen Stage-04 v1", "transcription_v1.txt", "key_v1.tsv", "unedited_decode.txt", "reading_v1.md", "word_audit_v1.tsv")


    # Verify constrained n>=2 key_constrained.tsv
    kc_rows = [ln.split("\t") for ln in (HERE / "key_constrained.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#") and not ln.startswith("code\t")]
    full_km = {ln.split("\t")[0]: ln.split("\t")[1] for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#") and not ln.startswith("code\t")}
    assert len(kc_rows) >= 30
    for r in kc_rows:
        assert int(r[5]) >= 2 and r[7] == "1.0000" and full_km.get(r[0]) == r[1], f"Constrained key mismatch: {r}"
    print(f"  [PASS] Constrained n>=2 key_constrained.tsv verified ({len(kc_rows)} codes, 100% purity, agrees with key.tsv).")

    # Verify pending MANIFEST_v2.sha256 if present
    man2 = HERE / "verification" / "MANIFEST_v2.sha256"
    if man2.is_file():
        for ln in man2.read_text(encoding="utf-8").splitlines():
            if ln.strip() and not ln.startswith("#"):
                dig, rel = ln.split("  ", 1)
                raw = (man2.parent / rel).read_bytes().replace(b"\r\n", b"\n")
                assert hashlib.sha256(raw).hexdigest() == dig, f"MANIFEST_v2 mismatch: {rel}"
        print("  [PASS] Pending verification/MANIFEST_v2.sha256 verified.")

    # Verify all 22 immutable files (16 v1 + 6 Stage-10 v2 freeze files)
    IMMUTABLE_22 = {
    "transcription_v1.txt": "91da5c2c92ddfd1982ac5a593bca3e0782494329c2433a158236d0b843b886d8",
    "PRE_HOLDOUT_SHA256SUMS.txt": "f04a3463679344677364413cf7f0fad82109e25cf138a62822a5e73800f99143",
    "PRE_HOLDOUT_SHA256SUMS.txt.tsq": "a9bcaaa9c8ef2180d6c79ffdf1d7697b91d3c10a0a5d37e04131e8fee2bc50fe",
    "PRE_HOLDOUT_SHA256SUMS.txt.tsr": "a8e78f55cb4d57f8803107616fb52d57a82648e0dcd76c50bb756fb4446ee177",
    "verification/holdout_v1.txt": "beb8432c61fb00b7a58b05924e9056b94c961da8dd7cb829387a6f06bd6185d4",
    "verification/key_v1.tsv": "c6976aad1e2677c650b446152ccac92178d77a36a8bc2ba8476f463d5dbf8ae0",
    "verification/MANIFEST_v1.sha256": "41cbc11205be57200130877af92aee7d8312c05a0857a2751793faa7fc67cfbc",
    "verification/MANIFEST_v1.sha256.tsq": "3768e75255fb6f4af828dea67c17bf208909e1e0b2689f15c7a4add08f2133a4",
    "verification/MANIFEST_v1.sha256.tsr": "f31510c787c93f1adbff74992ccf0486b6bcd6f31761e3ccaee105f911944453",
    "verification/PROTOCOL_v1.json": "9bb5e8c8962ba4e2f59456297daa7d27d0fa83b32089e14bb471f23406577357",
    "verification/reference_v1.txt": "861899b4afc80b6118972581cd617b6751024583c7f735bbed681ed83129b3a1",
    "verification/RESULT_v1.json": "3542b54cfbbe9216d3e67323299de41429c787cb7cca1f6b6aa10e1e67f77b20",
    "key_v1.tsv": "9f59ea04b24478fb5da943420c66239a64584ae576fd1774a5c651ff8f468ff7",
    "unedited_decode.txt": "abea5dba1b9b78b84f0294a8ab54769fbf70876fe2fc9e0e87ad17eb975ee5e3",
    "reading_v1.md": "569e44ebec70083357bd1ba0cd268be33c063f9271880017bede65239454230f",
    "word_audit_v1.tsv": "df40fde0cad913aeb31be69170babb9c4999169c09d4509101d27c7b77d5e79f",
    "verification/PROTOCOL_v2.json": "607be80458d560b4e10352183d6e9a647a3defb0b707081c0b4828a061783b6e",
    "verification/key_constrained_v2.tsv": "904f0b19a26164cd223630718236480276c7f4bf677c94ee722687b95a563f71",
    "verification/key_full_v2.tsv": "592eda6f1e81d0ff35f2a43521e2d5b828cb308cabec15f456d25c3460390e53",
    "verification/MANIFEST_v2.sha256": "12c09aeef9ca8965c9f819a485a68d947581bf0595ed44f5774c3a72cf805736",
    "verification/MANIFEST_v2.sha256.tsq": "c74aac7af3f409f9a478e9b36d17a7995c9761f08572316c7e74e27c1ff64bda",
    "verification/MANIFEST_v2.sha256.tsr": "69d2e96abfd341f75ef8f1b1a52ee56aa866642d9359642aeb9c369281329868"
}
    for rel, exp in IMMUTABLE_22.items():
        assert hashlib.sha256((HERE / rel).read_bytes()).hexdigest() == exp, f"IMMUTABLE_22 altered: {rel}"
    print("  [PASS] All 22 immutable files (16 v1 + 6 Stage-10 MANIFEST_v2) byte-for-byte untouched.")

    # Verify deterministic 4-sibling edition (140 groups, 0 zeros, decode_siblings == reading_siblings)
    km = {ln.split("\t")[0]: (ln.split("\t")[1], ln.split("\t")[4]) for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#") and not ln.startswith("code\t")}
    stx = [ln.strip() for ln in (HERE / "transcription_siblings.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    sdec = [ln.strip() for ln in (HERE / "decode_siblings.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    srd = [ln.strip() for ln in (HERE / "reading_siblings.md").read_text(encoding="utf-8").splitlines() if ln.startswith("- **HPBK_")]
    assert len(stx) == len(sdec) == len(srd)
    scnt = 0
    for tl, dl, rl in zip(stx, sdec, srd):
        lid, rest = tl.split(" ", 1)
        ed, er = [], []
        for t in rest.split():
            if is_cipher_tok(t):
                scnt += 1
                assert "0" not in t[3:]
                v, st = km.get(t, ("?", "open"))
                if st == "anchored" and v != "?":
                    ed.append(v); er.append(f"⟦{v}⟧")
                else:
                    ed.append(f"[?{t}]"); er.append(f"⟦[?{t}]⟧")
            elif t == "{text}":
                ed.append("{text}"); er.append("text")
            else:
                ed.append(t); er.append(t)
        assert dl == f"{lid} " + " ".join(ed) and rl == f"- **{lid}:** " + " ".join(er)
    assert scnt == 140
    print("  [PASS] Deterministic 4-sibling edition verified (140 groups, 0 zeros, decode_siblings == reading_siblings).")

    for rfn in ("RESULT_v1.json", "RESULT_v2.json", "RESULT_v2_constrained.json"):
        rj = json.loads((HERE / "verification" / rfn).read_text(encoding="utf-8"))
        assert rj["controls"]["n"] == 9999
    res = json.loads((HERE / "verification" / "RESULT_v1.json").read_text(encoding="utf-8"))
    assert res["controls"]["n"] == 9999 and res["p_empirical"] == 0.0001
    print("[verify_2647] ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
