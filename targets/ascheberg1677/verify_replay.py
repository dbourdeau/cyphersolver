#!/usr/bin/env python3
"""Deterministic replay of targets/ascheberg1677/key.tsv over all four Uppsala UB E 472 cipher texts."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.rstrip("\r\n")
        if not s or s.startswith("#"):
            continue
        parts = s.split("\t")
        if len(parts) >= 2:
            key[parts[0].strip()] = parts[1].strip()
    return key


def decode_file(src: Path, key: dict[str, str]) -> tuple[str, int, int]:
    out_lines = []
    total = mapped = 0
    for line in src.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            out_lines.append(line)
            continue
        dec = []
        for tok in s.split():
            if tok in ("|", "?"):
                dec.append(tok)
            else:
                total += 1
                if tok in key:
                    mapped += 1
                    dec.append(key[tok] if key[tok] else "·")
                else:
                    dec.append(f"[{tok}]")
        out_lines.append(" ".join(dec))
    return "\n".join(out_lines) + "\n", total, mapped


def main() -> int:
    key = load_key(HERE / "key.tsv")
    pairs = [
        ("transcription_0001_0002.txt", "decryption_0001_0002.txt"),
        ("transcription_0003.txt", "decryption_0003.txt"),
        ("transcription_0011_0012.txt", "decryption_0011_0012.txt"),
        ("transcription_0021.txt", "decryption_0021.txt"),
    ]
    write_mode = "--write" in sys.argv
    gtot = gmap = 0
    ok = True
    for tname, dname in pairs:
        text, total, mapped = decode_file(HERE / tname, key)
        gtot += total
        gmap += mapped
        dpath = HERE / dname
        if write_mode:
            dpath.write_text(text, encoding="utf-8")
        else:
            if not dpath.exists() or dpath.read_text(encoding="utf-8") != text:
                print(f"MISMATCH: {dname}")
                ok = False
        print(f"{tname:30s}: {mapped}/{total} tokens mapped ({100*mapped/total:.1f}%)")
    print(f"TOTAL: {gmap}/{gtot} tokens mapped ({100*gmap/gtot:.1f}%)")
    if not ok:
        return 1
    print("REPLAY OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
