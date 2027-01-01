#!/usr/bin/env python3
"""Apply key.tsv mechanically to transcription.txt for cameron1876sc/addition_2026-12-31.

Forward documents (p. 73, p. 75, p. 77): cipher (Col B) -> plain (Col A).
Inverse document (p. 76, 11:15 A.M.): clerk enciphered Col B -> Col A, so decryption applies the exact inverse Col A -> Col B.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_key():
    fwd = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("cipher\t"):
                continue
            parts = line.split("\t")
            fwd[parts[0].lower()] = parts[1].lower()
    inv = {v: k for k, v in fwd.items()}
    return fwd, inv


def load_docs():
    docs = []
    cur_id = None
    cur_dir = "forward"
    cur_lines = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for raw in f:
            s = raw.strip()
            if s.startswith("# DOC:"):
                if cur_id is not None:
                    docs.append((cur_id, cur_dir, cur_lines))
                parts = [p.strip() for p in s[2:].split("|")]
                cur_id = parts[0].split(":", 1)[1].strip()
                cur_dir = parts[1].split(":", 1)[1].strip()
                cur_lines = []
            elif s and not s.startswith("#"):
                cur_lines.append(s)
    if cur_id is not None:
        docs.append((cur_id, cur_dir, cur_lines))
    return docs


def decode_line(line, table):
    res = []
    for ch in line:
        if ch.isalpha():
            p = table.get(ch.lower(), "?")
            res.append(p.upper() if ch.isupper() else p)
        else:
            res.append(ch)
    return "".join(res)


def decode_all():
    fwd, inv = load_key()
    out = []
    for doc_id, direction, lines in load_docs():
        tbl = fwd if direction == "forward" else inv
        dec_lines = [decode_line(ln, tbl) for ln in lines]
        out.append((doc_id, direction, lines, dec_lines))
    return out


def main():
    decoded = decode_all()
    actual_lines = []
    tot_words = 0
    tot_letters = 0
    for doc_id, direction, clines, dlines in decoded:
        actual_lines.extend(dlines)
        joined = " ".join(clines).replace("= ", "")
        tot_words += len(joined.split())
        tot_letters += sum(1 for c in joined if c.isalpha())

    if "--check" in sys.argv:
        expected = []
        with open(os.path.join(HERE, "decryption.txt"), encoding="utf-8") as f:
            for raw in f:
                s = raw.strip()
                if not s or s.startswith("#"):
                    continue
                expected.append(s)
        assert actual_lines == expected, f"Mismatch:\n{actual_lines}\nvs\n{expected}"
        print(f"PASS: 4 docs, {tot_words} cipher words, {tot_letters} cipher letters reproduced cleanly")
    else:
        for doc_id, direction, _, dlines in decoded:
            print(f"# DOC: {doc_id} | DIRECTION: {direction}")
            for dl in dlines:
                print(dl)
            print()


if __name__ == "__main__":
    main()
