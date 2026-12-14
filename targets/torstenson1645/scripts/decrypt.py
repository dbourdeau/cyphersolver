#!/usr/bin/env python3
"""Mechanical decryption for targets/torstenson1645 (Riksarkivet R0001382, June-July 1645). Standard library only.

Usage:
    python scripts/decrypt.py <transcription.txt> [key.tsv]

Replaces every numeric cipher token using key.tsv, mapping NULL entries to a word-dividing space
and passing {cleartext} spans through verbatim. Tokens not in the key print as [nn].
Interspersed lowercase letter null strings (e.g., on 086R and 088R) are omitted as phrase dividers.
Note: in this cipher German 'w' is enciphered as doubled 'u' ('uu'); this script outputs raw
letter values without merging 'uu' -> 'w' so the mapping stays 1:1 mechanical.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_key(path=ROOT / "key.tsv"):
    k = {}
    for line in open(path, encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.rstrip("\n").split("\t")
        code = parts[0].strip()
        val = parts[1].strip() if len(parts) > 1 else ""
        if val == "NULL" or val == "":
            k[code] = " "
        elif val != "?":
            k[code] = val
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
                # Interspersed lowercase letter nulls on 086R/088R (e.g. z b m o, m b c d a r)
                if re.fullmatch(r"[a-z]+", tok):
                    if not out or out[-1] != " ":
                        out.append(" ")
                    continue
                m = re.match(r"^(\d+)([A-Za-z]+)?[:?]?$", tok)
                if m:
                    c, suf = m.group(1), m.group(2) or ""
                    out.append(key.get(c, f"[{c}]") + suf)
    return re.sub(r" +", " ", "".join(out)).strip()


def main():
    key_path = sys.argv[2] if len(sys.argv) > 2 else ROOT / "key.tsv"
    key = load_key(key_path)
    for line in open(sys.argv[1], encoding="utf-8"):
        line = line.rstrip("\r\n")
        m = re.match(r"^([PH][0-9A-Za-z_]+)[:\t]\s*(.*)$", line)
        if m:
            print(f"{m.group(1)}\t{decrypt_line(m.group(2), key)}")


if __name__ == "__main__":
    main()
