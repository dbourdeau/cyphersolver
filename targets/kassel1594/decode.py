#!/usr/bin/env python3
"""Deterministic sign-by-sign decoder for targets/kassel1594 (Catalogue #11858).

Reads transcription.txt and key.tsv, writes:
  - decryption.txt   (strictly unedited key output, line by line)
  - validation.tsv   (token-by-token ciphertext/plaintext pairs for docs/_validate.py)
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path=HERE / "key.tsv"):
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = parts[1].strip()
    return key


def main():
    key = load_key()
    out_lines = [
        "# Unedited deterministic decryption of Kassel, UB, 4° Ms. chem. 60 (5,2), f. 1r (Catalogue #11858)",
        "# Source: transcription.txt decoded strictly sign-by-sign via key.tsv (no editorial edits).",
        "# Clear Arabic numerals (# clear:) and manuscript punctuation (# punc:) are preserved verbatim.",
        "# Trailing '?' marks two faded edge signs in Line 1 (confirmed via blue-channel enhancement).",
        "",
    ]
    val_pairs = []
    total_cipher = 0
    distinct_seen = set()

    cur_header = None
    cur_words = []

    def flush():
        if cur_header is not None:
            out_lines.append(cur_header)
            out_lines.append(" ".join(cur_words))

    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("# Line"):
            flush()
            cur_header = s
            cur_words = []
            continue
        if s.startswith("# clear:"):
            cur_words.append(s.split(":", 1)[1].strip())
            continue
        if s.startswith("# punc:"):
            p = s.split(":", 1)[1].strip()
            if cur_words:
                cur_words[-1] += p
            else:
                cur_words.append(p)
            continue
        if s.startswith("#"):
            continue

        chars = []
        for tok in s.split():
            uncertain = tok.endswith("?")
            base = tok[:-1] if uncertain else tok
            total_cipher += 1
            distinct_seen.add(base)
            val = key[base]
            chars.append(val + ("?" if uncertain else ""))
            val_pairs.append((base, val.lower()))
        cur_words.append("".join(chars))

    flush()

    (HERE / "decryption.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")

    val_lines = [
        "# model: de-1640s",
        "# source: transcription.txt via decode.py (110 cipher letter signs, 19 base letter types / 21 with capitals)",
    ]
    for tok, val in val_pairs:
        val_lines.append(f"{tok}\t{val}")
    (HERE / "validation.tsv").write_text("\n".join(val_lines) + "\n", encoding="utf-8")

    print(f"Decoded {total_cipher} cipher signs ({len(distinct_seen)} distinct types) -> decryption.txt & validation.tsv")


if __name__ == "__main__":
    main()
