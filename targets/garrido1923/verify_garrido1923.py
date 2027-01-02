#!/usr/bin/env python3
"""CRLF-safe bundle verifier for garrido1923 (CM_CFCE_0020_2939 p. 5 + sibling pp. 21-24 / p. 29).

Flags:
  --strict-lf   fail if any bundle text file has CRLF, CR, BOM, or em/en-dash
  --regen-sums  regenerate SHA256SUMS.txt (leaves NOTES.md and profile.json unlocked)
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNLOCKED = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
TEXT_EXTS = {".py", ".md", ".txt", ".json", ".tsv"}
PATH_RE = re.compile(r"[A-Za-z]:\\|/Users/|/home/")
CODENAME_RE = re.compile(r"\b(?:helium|argon|neon|carbon|hydrogen|claude-opus|claude-fable)\b", re.I)
BARE_HASH_RE = re.compile(r"(?<!PR )(?<!review of )(?<!issue )(?<!Issue )" + chr(35) + r"\d+")
ALPH = "abcdefghijklmnopqrstuvwxyz"
OYYY = (14, 24, 24, 24)


def dec_4row(codes: list[str], shifts: tuple[int, int, int, int] = OYYY) -> str:
    out = []
    for cs in codes:
        n = int(cs)
        idx = (n - 1) if n != 0 else 99
        r = min(idx // 26, 3)
        col = idx % 26
        out.append(ALPH[(col + shifts[r]) % 26])
    return "".join(out)


def sha256_lf(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def tracked_files() -> list[Path]:
    return sorted(p for p in HERE.iterdir() if p.is_file() and p.name not in UNLOCKED)


def regen_sums() -> None:
    lines = [f"{sha256_lf(p)}  {p.name}" for p in tracked_files()]
    (HERE / "SHA256SUMS.txt").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(f"Regenerated SHA256SUMS.txt ({len(lines)} entries)")


def main() -> int:
    args = sys.argv[1:]
    if "--regen-sums" in args:
        regen_sums()
        return 0
    strict_lf = "--strict-lf" in args
    errors: list[str] = []

    for p in HERE.rglob("*"):
        if "__pycache__" in p.parts:
            continue
        if p.is_file() and p.suffix.lower() not in TEXT_EXTS:
            errors.append(f"unexpected non-text file: {p.name}")

    sums_path = HERE / "SHA256SUMS.txt"
    if not sums_path.exists():
        errors.append("missing SHA256SUMS.txt")
    else:
        seen = set()
        for raw in sums_path.read_text(encoding="utf-8").splitlines():
            if not raw.strip():
                continue
            digest, fname = raw.split("  ", 1)
            if fname in {"NOTES.md", "profile.json"}:
                errors.append(f"unlocked file must not be in SHA256SUMS.txt: {fname}")
            fp = HERE / fname
            if not fp.exists():
                errors.append(f"missing checksummed file: {fname}")
            elif sha256_lf(fp) != digest:
                errors.append(f"sha256 mismatch for {fname}")
            seen.add(fname)
        for p in tracked_files():
            if p.name not in seen:
                errors.append(f"tracked file missing from SHA256SUMS.txt: {p.name}")
        for req in ("replay.json", "replay.tsv"):
            if req not in seen:
                errors.append(f"required replay artifact missing from SHA256SUMS.txt: {req}")

    for p in sorted(HERE.iterdir()):
        if not p.is_file() or p.suffix.lower() not in TEXT_EXTS:
            continue
        raw = p.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"UTF-8 BOM detected: {p.name}")
        if strict_lf and (b"\r\n" in raw or b"\r" in raw):
            errors.append(f"CRLF/CR detected under --strict-lf: {p.name}")
        txt = raw.decode("utf-8")
        if "\u2014" in txt or "\u2013" in txt:
            errors.append(f"Unicode em/en-dash detected: {p.name}")
        if PATH_RE.search(txt) and p.name != Path(__file__).name:
            errors.append(f"leaked local path pattern in {p.name}")
        if CODENAME_RE.search(txt) and p.name != Path(__file__).name:
            errors.append(f"internal model codename in {p.name}")
        bad_hash = BARE_HASH_RE.findall(txt)
        if bad_hash:
            errors.append(f"bare/catalogue GitHub auto-link in {p.name}: {bad_hash[:5]}")

    # Programmatically verify full transcription_pp21_24.txt against key_oyyy.tsv (O-Y-Y-Y [14,24,24,24])
    tp21 = HERE / "transcription_pp21_24.txt"
    kp21 = HERE / "key_oyyy.tsv"
    if not tp21.exists() or not kp21.exists():
        errors.append("missing transcription_pp21_24.txt or key_oyyy.tsv")
    else:
        toks = [t for ln in tp21.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.strip().startswith("#") for t in ln.strip().split("-")]
        if len(toks) != 669 or len(set(toks)) != 77:
            errors.append(f"pp21_24 count mismatch: {len(toks)} tokens, {len(set(toks))} distinct")
        km = {ln.split("\t")[0]: ln.split("\t")[1] for ln in kp21.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")}
        for code, ch in km.items():
            if dec_4row([code], OYYY) != ch:
                errors.append(f"key_oyyy.tsv mismatch on {code}: {ch}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1
    print(f"PASS: verify_{HERE.name}.py (strict_lf={strict_lf}, pp21_24_OYYY_669_verified=True)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
