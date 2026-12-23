#!/usr/bin/env python3
"""Deterministic decoder for targets/kassel1586 (Catalogue #11861).

Applies key.tsv sign-by-sign to transcription.txt (all 4 folios: *1r, 22r, 39v, 43r).
Because Greek chi is polyphonic (h in theil/mach/fleucht, initial f in flissen/feur/fleucht),
the deterministic raw decryption outputs 'h' everywhere for chi (unedited); the reading notes
and marks initial f. Writes decryption.txt and validation.tsv.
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
        "# Unedited deterministic decryption of Kassel, UB, 4° Ms. chem. 60 (3,3), ff. *1r, 22r, 39v, 43r (Catalogue #11861)",
        "# Source: transcription.txt decoded strictly sign-by-sign via key.tsv (no editorial edits).",
        "# Note: polyphonic Greek chi is printed uniformly as 'h' here (initial 'f' in flissen/feur/fleucht is resolved in reading_de.md).",
        "# Unresolved hapax psi on f. 39v L3 is printed as '[psi]'.",
        "",
    ]
    val_pairs = []
    total_cipher = 0
    distinct_seen = set()

    cur_line = None
    cur_words = []

    def flush():
        if cur_line is not None:
            out_lines.append(cur_line)
            out_lines.append(" ".join(cur_words))

    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("=="):
            flush()
            cur_line = None
            cur_words = []
            out_lines.append("")
            out_lines.append(s)
            continue
        if s.startswith("# Line"):
            flush()
            cur_line = s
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
            if val == "?":
                chars.append(f"[{base}]")
                val_pairs.append((base, "?"))
            else:
                chars.append(val + ("?" if uncertain else ""))
                val_pairs.append((base, val))
        cur_words.append("".join(chars))

    flush()
    (HERE / "decryption.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")

    val_lines = [
        "# model: de-1640s",
        "# source: transcription.txt via decode.py (all 4 folios, *1r, 22r, 39v, 43r)",
    ]
    for tok, val in val_pairs:
        val_lines.append(f"{tok}\t{val}")
    (HERE / "validation.tsv").write_text("\n".join(val_lines) + "\n", encoding="utf-8")
    print(f"Decoded {total_cipher} cipher signs ({len(distinct_seen)} distinct types) -> decryption.txt & validation.tsv")


if __name__ == "__main__":
    main()
