#!/usr/bin/env python3
"""Bundle integrity & numeric-parity verifier for limantour1893 (catalogue 11956).

Checks:
  - UTF-8 decode, zero BOM, zero em/en-dashes (U+2014 / U+2013) on locked files
    (NOTES.md, profile.json, and SHA256SUMS.txt are unlocked and exempt from dash checks
    so maintainer edits at merge cannot break verification)
  - Optional --strict-lf check for Unix LF line endings
  - No leaked local filesystem paths or internal model codenames
  - SHA256SUMS.txt verification (NOTES.md, profile.json, SHA256SUMS.txt excluded from lock)
  - Optional --check-full-json PATH asserting numeric parity with NOTES.md and profile.json
"""
import argparse
import hashlib
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
UNLOCKED = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
PATH_RE = re.compile(r"(?:[A-Za-z]:\\|/" + r"Users/|/" + r"home/)")
CODENAME_RE = re.compile(r"\b(?:helium|argon|neon|carbon|hydrogen|orchestrator)\b", re.I)


def sha256_lf_normalized(p):
    data = p.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return hashlib.sha256(data).hexdigest()


def locked_files():
    return sorted(
        p for p in HERE.iterdir()
        if p.is_file() and p.name not in UNLOCKED and not p.name.startswith(".")
    )


def regen_sums():
    lines = [f"{sha256_lf_normalized(p)}  {p.name}" for p in locked_files()]
    (HERE / "SHA256SUMS.txt").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(f"Wrote SHA256SUMS.txt ({len(lines)} files)")


def check_all(strict_lf=False, full_json_path=None):
    errors = []
    for p in sorted(HERE.iterdir()):
        if not p.is_file():
            continue
        raw = p.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"{p.name}: UTF-8 BOM found")
        if strict_lf and (b"\r" in raw):
            errors.append(f"{p.name}: CR/CRLF found under --strict-lf")
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError as e:
            errors.append(f"{p.name}: invalid UTF-8: {e}")
            continue
        if p.name not in UNLOCKED and ("\u2014" in txt or "\u2013" in txt):
            errors.append(f"{p.name}: Unicode em/en-dash found")
        if p.name != pathlib.Path(__file__).name:
            if PATH_RE.search(txt):
                errors.append(f"{p.name}: local path leaked")
            if CODENAME_RE.search(txt):
                errors.append(f"{p.name}: internal model codename found")

    sums_path = HERE / "SHA256SUMS.txt"
    if not sums_path.exists():
        errors.append("SHA256SUMS.txt missing")
    else:
        recorded = {}
        for ln in sums_path.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            digest, fname = ln.split(None, 1)
            recorded[fname.strip()] = digest.strip()
        for p in locked_files():
            actual = sha256_lf_normalized(p)
            exp = recorded.get(p.name)
            if exp != actual:
                errors.append(f"SHA256 mismatch for {p.name}: expected {exp}, got {actual}")
        extra = set(recorded) - {p.name for p in locked_files()}
        if extra:
            errors.append(f"SHA256SUMS.txt lists unexpected/unlocked files: {sorted(extra)}")

    if full_json_path:
        data = json.loads(pathlib.Path(full_json_path).read_text(encoding="utf-8"))
        notes = (HERE / "NOTES.md").read_text(encoding="utf-8")
        prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
        doc = prof["documents"][0]
        if doc["length"]["tokens"] != data["cipher_tokens_1893"]:
            errors.append("profile tokens mismatch with --full JSON")
        if doc["length"]["distinct"] != data["cipher_types_1893"]:
            errors.append("profile distinct mismatch with --full JSON")
        if prof["outcome"]["fraction_read"] != data["fraction_read_1893"]:
            errors.append("profile fraction_read mismatch with --full JSON")
        checks = [
            str(data["post_hoc_p_op_tokens_binom"]),
            str(data["post_hoc_p_op_types_binom"]),
            str(data["post_hoc_p_opor_types_binom"]),
            str(data["miller_1882_exact_hits_1893_before_ocr_fix"]),
            str(data["miller_1882_total_hits_1893_with_ocr_fix"]),
            str(data["miller_1882_exact_hits_1903_known"]),
            str(data["uniform_100k_check"]["residual"]),
            str(data["compound_numeral_check"]["oppressing_9333_at_250k"]),
            str(data["compound_numeral_check"]["opsiometer_9337_at_250k"]),
            str(data["compound_numeral_check"]["oracular_9348_one_ins"]),
            str(data["solved_tokens_1893"]),
            str(data["fraction_read_1893"]),
        ]
        for needle in checks:
            if needle not in notes:
                errors.append(f"NOTES.md missing verbatim --full JSON value: {needle}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print(f"OK: {len(locked_files())} locked files verified" + (" (strict LF)" if strict_lf else "") + (" + full-JSON parity" if full_json_path else ""))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict-lf", action="store_true")
    ap.add_argument("--regen-sums", action="store_true")
    ap.add_argument("--check-full-json", type=str, default=None)
    args = ap.parse_args()
    if args.regen_sums:
        regen_sums()
        return 0
    return check_all(strict_lf=args.strict_lf, full_json_path=args.check_full_json)


if __name__ == "__main__":
    raise SystemExit(main())
