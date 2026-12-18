#!/usr/bin/env python3
"""Deterministic replay of targets/lindenow1675/key.tsv over all four 1675 letters."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split("\t")
        if len(parts) >= 2:
            key[parts[0].strip()] = parts[1].strip()
    return key


def decode_file(src: Path, key: dict[str, str]) -> tuple[str, int, int]:
    out_lines = []
    total = known = 0
    for line in src.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            out_lines.append(line)
            continue
        dec = []
        for tok in s.split():
            if tok == "|":
                dec.append("|")
            else:
                total += 1
                if tok in key:
                    known += 1
                    dec.append(key[tok])
                else:
                    dec.append(f"[{tok}]")
        out_lines.append(" ".join(dec))
    return "\n".join(out_lines) + "\n", total, known


def main() -> int:
    key = load_key(HERE / "key.tsv")
    pairs = [
        ("transcription_014_022.txt", "decryption_014_022.txt"),
        ("transcription_071.txt", "decryption_071.txt"),
        ("transcription_130.txt", "decryption_130.txt"),
    ]
    write_mode = "--write" in sys.argv
    grand_total = grand_known = 0
    ok = True
    for tname, dname in pairs:
        text, total, known = decode_file(HERE / tname, key)
        grand_total += total
        grand_known += known
        dpath = HERE / dname
        if write_mode:
            dpath.write_text(text, encoding="utf-8")
        else:
            if not dpath.exists() or dpath.read_text(encoding="utf-8") != text:
                print(f"MISMATCH: {dname}")
                ok = False
        print(f"{tname:26s}: {known}/{total} tokens mapped ({100*known/total:.1f}%)")
    print(f"TOTAL: {grand_known}/{grand_total} tokens mapped ({100*grand_known/grand_total:.1f}%)")
    if not ok:
        return 1
    print("REPLAY OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
