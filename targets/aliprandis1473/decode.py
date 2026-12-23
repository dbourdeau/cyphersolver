"""Deterministic replay script for DECODE R5512 (targets/aliprandis1473).

Applies key.tsv to r5512_signs.txt, preserving bracketed groups ([80], [70], [22], etc.),
and compares line for line with r5512_decryption.txt. No network access, no images.

    python decode.py            # print replay and verify against r5512_decryption.txt
    python decode.py --write    # write r5512_decryption.txt
    python decode.py --v2       # verify r5512_signs_v2.txt against r5512_decryption_v2.txt
    python decode.py --v2 --write  # write r5512_decryption_v2.txt
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_key(path=HERE / "key.tsv"):
    with open(path, encoding="utf-8") as f:
        return {row["sign"]: row["value"] for row in csv.DictReader(f, delimiter="\t")}


def decode_lines(signs_path=HERE / "r5512_signs.txt", key=None):
    if key is None:
        key = load_key()
    out = []
    slots = 0
    for raw in Path(signs_path).read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        num, *words = raw.split()
        decoded_words = []
        for w in words:
            slots += 1
            if re.fullmatch(r"\[[^\]]+\]", w):
                decoded_words.append(w)
            else:
                decoded_words.append("".join(key[ch] for ch in w))
        out.append(f"{num} " + " ".join(decoded_words))
    return out, slots


def main():
    v2 = "--v2" in sys.argv
    signs = HERE / ("r5512_signs_v2.txt" if v2 else "r5512_signs.txt")
    dest = HERE / ("r5512_decryption_v2.txt" if v2 else "r5512_decryption.txt")
    lines, slots = decode_lines(signs_path=signs)
    text = "\n".join(lines) + "\n"
    if "--write" in sys.argv:
        dest.write_text(text, encoding="utf-8", newline="\n")
        print(f"Wrote {dest.name}: {len(lines)} lines, {slots} slots")
        return
    if dest.exists():
        expected = dest.read_text(encoding="utf-8")
        mismatches = [
            (a, b) for a, b in zip(lines, expected.splitlines()) if a != b
        ]
        if text != expected:
            print(f"MISMATCH ({len(mismatches)} line(s))", file=sys.stderr)
            for a, b in mismatches:
                print(f"  got: {a}\n  exp: {b}", file=sys.stderr)
            sys.exit(1)
        print(f"OK: {len(lines)} lines, {slots} slots, 0 mismatch")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
