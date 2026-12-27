#!/usr/bin/env python3
"""Raw decipherment of BnF fr. 20651, f. 81v, lines 7-29.
Usage: python3 decode.py [transcription_f81v.tsv] [key_f81v.tsv]
Every sign is replaced by its value in the key and nothing else is done:
slips stay in, holes stay empty. "." joins the signs of a word group, "?" is a doubtful
sign, [ ] is clear text on the page. Standard library only."""
import os
import sys


def rows(path):
    with open(path, encoding="utf-8") as f:
        lines = [l.rstrip("\n").split("\t") for l in f if l.strip() and not l.startswith("#")]
    head = lines[0]
    return [dict(zip(head, l + [""] * (len(head) - len(l)))) for l in lines[1:]]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    tr = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "transcription_f81v.tsv")
    ky = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "key_f81v.tsv")
    key = {r["sign"]: r["value"] for r in rows(ky)}
    out, order = {}, []
    for r in rows(tr):
        if r["line"] not in out:
            out[r["line"]] = []
            order.append(r["line"])
        line, sign = out[r["line"]], r["sign"]
        if sign.startswith("["):            # clear text
            line.append(" " + sign + " ")
        elif sign == "/":                   # the clerk's word stroke
            line.append(" ")
        elif sign == "(hole)":              # a letter supplied by us: not on the page
            continue
        elif key[sign] == "(cancels)":      # cancels the sign before it
            line.pop()
        elif key[sign] == "(repeats)":      # repeats the sign before it
            line.append(line[-1])
        else:
            line.append(key[sign] + ("?" if "?" in r["mark"] else ""))
    for n in order:
        text = ""
        for t in out[n]:
            text += ("." if text and not text.endswith(" ") and not t.startswith(" ") else "") + t
        print("81v" + n, text.strip())


if __name__ == "__main__":
    main()
