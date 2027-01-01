#!/usr/bin/env python3
"""Apply key.tsv mechanically to transcription.txt for dockray1876.

Clear-text codewords/names enclosed in <...> on the Western Union blanks pass through verbatim.
"""
import os, re, sys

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
    return fwd


def load_docs():
    docs = []
    cur_id = None
    cur_lines = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for raw in f:
            s = raw.strip()
            if s.startswith("# DOC:"):
                if cur_id is not None:
                    docs.append((cur_id, cur_lines))
                parts = [p.strip() for p in s[2:].split("|")]
                cur_id = parts[0].split(":", 1)[1].strip()
                cur_lines = []
            elif s and not s.startswith("#"):
                cur_lines.append(s)
    if cur_id is not None:
        docs.append((cur_id, cur_lines))
    return docs


def decode_line(line, table):
    out = []
    pos = 0
    for m in re.finditer(r"<[^>]+>", line):
        # decode segment before clear-text token
        for ch in line[pos:m.start()]:
            if ch.isalpha():
                p = table.get(ch.lower(), "?")
                out.append(p.upper() if ch.isupper() else p)
            else:
                out.append(ch)
        out.append(m.group(0))
        pos = m.end()
    for ch in line[pos:]:
        if ch.isalpha():
            p = table.get(ch.lower(), "?")
            out.append(p.upper() if ch.isupper() else p)
        else:
            out.append(ch)
    return "".join(out)


def cipher_words_of(lines):
    joined = " ".join(lines)
    # strip clear-text <...> tokens
    only_c = re.sub(r"<[^>]+>", " ", joined)
    return [w for w in re.findall(r"[A-Za-z]+", only_c)]


def decode_all():
    fwd = load_key()
    out = []
    for doc_id, lines in load_docs():
        dec_lines = [decode_line(ln, fwd) for ln in lines]
        out.append((doc_id, lines, dec_lines))
    return out


def main():
    decoded = decode_all()
    actual_lines = []
    tot_words = 0
    tot_letters = 0
    for doc_id, clines, dlines in decoded:
        actual_lines.extend(dlines)
        cws = cipher_words_of(clines)
        tot_words += len(cws)
        tot_letters += sum(len(w) for w in cws)

    if "--check" in sys.argv:
        expected = []
        with open(os.path.join(HERE, "decryption.txt"), encoding="utf-8") as f:
            for raw in f:
                s = raw.strip()
                if not s or s.startswith("#"):
                    continue
                expected.append(s)
        assert actual_lines == expected, f"Mismatch:\n{actual_lines}\nvs\n{expected}"
        print(f"PASS: {len(decoded)} docs, {tot_words} cipher words, {tot_letters} cipher letters reproduced cleanly")
    else:
        for doc_id, _, dlines in decoded:
            print(f"# DOC: {doc_id}")
            for dl in dlines:
                print(dl)
            print()


if __name__ == "__main__":
    main()
