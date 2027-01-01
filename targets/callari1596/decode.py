#!/usr/bin/env python3
"""Apply key.tsv to transcription.txt, nothing corrected.

Cleartext words stand in { }, separators (|, /, //) and damaged spots ([?]) are
passed through verbatim. Every cipher token maps deterministically to one value.

    python3 decode.py            writes decryption.txt
    python3 decode.py --check    compares against decryption.txt, exit 1 on diff
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path):
    key = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key[row["token"]] = row["value"]
    return key


def decode(trans_path, key):
    out = [
        "# transcription.txt with key.tsv applied by decode.py, nothing corrected",
        "# Cleartext words appear in { }; separators |, /, // and damaged spots [?] preserved.",
    ]
    for line in pathlib.Path(trans_path).read_text(encoding="utf-8").splitlines():
        raw = line.strip()
        if not raw or raw.startswith("#"):
            continue
        lbl, _, body = raw.partition(":")
        parts = []
        for tok in re.findall(r"\{[^}]*\}|\S+", body.strip()):
            if tok.startswith("{") and tok.endswith("}"):
                parts.append(tok)
            else:
                if tok not in key:
                    raise KeyError(f"Unknown token {tok!r} on {lbl}")
                parts.append(key[tok])
        out.append(f"{lbl}: {''.join(parts)}")
    return "\n".join(out) + "\n"


def main():
    key = load_key(HERE / "key.tsv")
    text = decode(HERE / "transcription.txt", key)
    out_path = HERE / "decryption.txt"
    if "--check" in sys.argv:
        ok = out_path.exists() and out_path.read_text(encoding="utf-8") == text
        print("reproduces" if ok else "DIFFERS")
        sys.exit(0 if ok else 1)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
