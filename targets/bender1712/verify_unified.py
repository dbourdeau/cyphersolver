"""Deterministic mechanical replay of key_unified_1712.tsv on the February and March 1712 letters.

Applies key_unified_1712.tsv to transcription_221_222.txt (23 February 1712 closing + P.S.)
and transcription_230_231.txt (March 1712, citing 21 February 1712), verifying byte-for-byte
agreement with decryption_221_222.txt and decryption_230_231.txt. Leaves main's 18 June 1712
files and verify_replay.py untouched.

Usage:
    python3 targets/bender1712/verify_unified.py
    python3 targets/bender1712/verify_unified.py --write
"""
import argparse
import re
import sys
from pathlib import Path

T = Path(__file__).resolve().parent


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            key[parts[0].strip()] = parts[1].strip()
    return key


def decode_file(tr_path: Path, key: dict[str, str], header: str) -> tuple[str, int, int, list[tuple[str, str]]]:
    out_lines = [header]
    total = 0
    mapped = 0
    unmapped: list[tuple[str, str]] = []
    for line in tr_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        prefix, body = line.split(":", 1)
        tokens = re.findall(r"<[^>]+>|\S+", body)
        out_toks = []
        for tok in tokens:
            if tok.startswith("<"):
                out_toks.append(tok)
            else:
                total += 1
                clean = tok.rstrip("?")
                if clean in key and not key[clean].startswith("‹"):
                    mapped += 1
                    val = key[clean]
                    out_toks.append("()" if val == "<null>" else val)
                else:
                    out_toks.append(f"[{tok}]")
                    unmapped.append((prefix, tok))
        out_lines.append(f"{prefix}: " + " ".join(out_toks))
    return "\n".join(out_lines) + "\n", total, mapped, unmapped


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write decryption files before verifying")
    args = ap.parse_args()

    key = load_key(T / "key_unified_1712.tsv")
    print(f"Loaded key_unified_1712.tsv: {len(key)} entries")

    jobs = [
        (
            "transcription_221_222.txt",
            "decryption_221_222.txt",
            "# Mechanical replay of key_unified_1712.tsv on transcription_221_222.txt (23 February 1712 closing + P.S.)",
        ),
        (
            "transcription_230_231.txt",
            "decryption_230_231.txt",
            "# Mechanical replay of key_unified_1712.tsv on transcription_230_231.txt (March 1712, citing 21 February 1712)",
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
            print(f"FAIL: {dec_name} differs from mechanical replay of key_unified_1712.tsv", file=sys.stderr)
            return 1
        print(f"  {dec_name}: {mapped}/{total} ({100*mapped/total:.2f}%) groups mapped; unmapped ({len(unmapped)}): {unmapped}")

    print("OK: mechanical decryptions for 221-222 and 230-231 verified byte-for-byte.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
