#!/usr/bin/env python3
"""Mechanical decryption for targets/horn1630 (Field Marshal Gustaf Horn, Oct-Nov 1630, Riksarkivet R0000795). Standard library only."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_key(path=ROOT / "key.tsv"):
    k = {}
    for line in open(path, encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.rstrip("\n").split("\t")
        if len(parts) >= 2 and parts[1].strip():
            k[parts[0].strip()] = parts[1].strip()
    return k


def decrypt_line(body, key):
    parts = re.split(r"(\{[^}]*\})", body)
    out = []
    for p in parts:
        if not p:
            continue
        if p.startswith("{"):
            out.append(" " + p + " ")
        else:
            for tok in p.split():
                c = tok.rstrip("?")
                val = key.get(c, f"[{c}]")
                if val.startswith("["):
                    out.append(" " + val + " ")
                else:
                    out.append(val)
    return re.sub(r" +", " ", "".join(out)).strip()


def main():
    key_path = sys.argv[2] if len(sys.argv) > 2 else ROOT / "key.tsv"
    key = load_key(key_path)
    for line in open(sys.argv[1], encoding="utf-8"):
        line = line.rstrip("\r\n")
        m = re.match(r"^(H79_L\d+):\s*(.*)$", line)
        if m:
            print(f"{m.group(1)}\t{decrypt_line(m.group(2), key)}")


if __name__ == "__main__":
    main()
