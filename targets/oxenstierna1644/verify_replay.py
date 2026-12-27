"""Deterministic mechanical replay for targets/oxenstierna1644.

Applies all sure (non-'?') entries of key.tsv to transcription.txt (Letter 60, 7/17 June 1644)
and transcription_gjorwell_siblings.txt (Letters 54, 55, 56 from Gjörwell Vol. 1, 1810-1815),
verifying byte-for-byte agreement with decryption.txt and decryption_gjorwell_siblings.txt.

Usage:
    python3 targets/oxenstierna1644/verify_replay.py
    python3 targets/oxenstierna1644/verify_replay.py --write
"""
import argparse
import re
import sys
from pathlib import Path

T = Path(__file__).resolve().parent


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2 and not parts[1].endswith("?"):
            key[parts[0].strip()] = parts[1].strip()
    return key


def decode_file(tr_path: Path, key: dict[str, str], header: str) -> tuple[str, int, int, list[str]]:
    out_lines = [header]
    total = 0
    mapped = 0
    unmapped: list[str] = []
    for line in tr_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        prefix, body = line.split(":", 1)
        tokens = re.findall(r"\{[^}]*\}|\S+", body)
        out_toks = []
        for tok in tokens:
            if tok.startswith("{"):
                continue
            total += 1
            if tok in key:
                mapped += 1
                out_toks.append(key[tok])
            else:
                out_toks.append(f"[{tok}]")
                unmapped.append(f"{prefix}:{tok}")
        out_lines.append(f"{prefix}: " + " ".join(out_toks))
    return "\n".join(out_lines) + "\n", total, mapped, unmapped


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write decryption files before verifying")
    args = ap.parse_args()

    key = load_key(T / "key.tsv")
    print(f"Loaded key.tsv (sure entries): {len(key)}")

    jobs = [
        (
            "transcription.txt",
            "decryption.txt",
            "# Unedited output of key.tsv (values without ?), one token per group; [n] = no sure value",
        ),
        (
            "transcription_gjorwell_siblings.txt",
            "decryption_gjorwell_siblings.txt",
            "# Unedited output of key.tsv (values without ?) on Gjörwell Vol. 1 Letters 54-56; [n] = no sure value",
        ),
    ]
    for tr_name, dec_name, header in jobs:
        rendered, total, mapped, unmapped = decode_file(T / tr_name, key, header)
        dec_path = T / dec_name
        if args.write:
            dec_path.write_text(rendered, encoding="utf-8")
        if not dec_path.exists():
            print(f"FAIL: {dec_name} missing (run with --write)", file=sys.stderr)
            return 1
        actual = dec_path.read_text(encoding="utf-8")
        if actual != rendered:
            print(f"FAIL: {dec_name} differs from mechanical replay of key.tsv", file=sys.stderr)
            return 1
        print(f"  {dec_name}: {mapped}/{total} ({100*mapped/total:.2f}%) groups mapped; unmapped ({len(unmapped)}): {unmapped}")

    print("OK: mechanical decryptions verified byte-for-byte.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
