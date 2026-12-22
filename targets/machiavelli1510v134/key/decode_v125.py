"""Deterministic replay decoder for Carte Machiavelli V/125 (catalogue 2910).

Reads key/V125_key_map.tsv and transcription/V125_full_l1-17.txt sign by sign
with zero post-hoc edits. Leaves the frozen key/KEY.tsv and key/decode.py untouched.

Usage (from targets/machiavelli1510v134/):
    python key/decode_v125.py key/V125_key_map.tsv transcription/V125_full_l1-17.txt
"""
import sys


def load_key(path):
    table = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            table[parts[0]] = parts[1]
    return table


def decode_line(tokens, table):
    return "".join(table[t] for t in tokens)


def main(argv):
    if len(argv) != 3:
        print("Usage: python decode_v125.py <key_map.tsv> <transcription.txt>", file=sys.stderr)
        return 2
    table = load_key(argv[1])
    total = 0
    with open(argv[2], encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            label, _, rest = s.partition(":")
            tokens = rest.split()
            total += len(tokens)
            print(f"{label.strip()} {decode_line(tokens, table)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
