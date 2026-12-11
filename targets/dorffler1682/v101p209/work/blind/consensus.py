#!/usr/bin/env python3
"""Majority text of the two blind readings A and B of a page.

Rule, fixed before any decoding: the first reading of a group is the one most readers gave first
(reader A's where they differ); after each / stand all other readings either reader gave. Clear
words are reader A's. The readers' own marks for punctuation and for strokes over or under a group
are dropped from the number row and listed after it; a reader's alternative that would cut one
group into two (346 or 34 and 6) is listed too, not put after a slash.

    python3 dorffler-1684/blind/consensus.py                         # image 209 right, the counted text
    python3 dorffler-1684/blind/consensus.py dorffler-1684/witness-206/blind   # image 206 right
"""
import re, sys
from pathlib import Path

def rows(path):
    out = {}
    for l in path.read_text().splitlines():
        m = re.match(r"^\s*(R\d\d) \| (.*)$", l.rstrip())
        if m and m.group(1) not in out:
            out[m.group(1)] = m.group(2)
    return out

def tokens(body, notes, who, k):
    n = 0
    for part in re.split(r"(\{[^}]*\})", body):
        if part.startswith("{"):
            yield "c", part; continue
        part = re.sub(r"\s/\s", " ", part).replace("]", " ")
        for m in re.finditer(r"(\d+)([;,])\s*(?=\d)", part):   # a comma or semicolon in the place of the dot
            notes.append(f"{k}: reader {who} writes {m.group(2)!r} after {m.group(1)}")
        part = re.sub(r"(?<=\d)[;,]\s*(?=\d)", ".", part)
        for t in re.split(r"[.\s]+", part.strip()):
            if not t:
                continue
            m = re.fullmatch(r"(\d+(?:[\"_]*/\d+[\"_]*)*)([\"_,;:|]*)", t)
            if not m:   # a number followed by a split alternative, e.g. 346/34 then 6
                raise SystemExit(f"{who} {k}: cannot read token {t!r}")
            n += 1
            marks = re.sub(r"[\d/]", "", t)
            if marks:
                notes.append(f"{k} group {n}: reader {who} writes {t}")
            yield "n", re.sub(r"[\"_,;:|]", "", t)

SPLIT = {"346/34.6": "346"}  # reader A of image 206, R05: "no dot that I can see; it could be two groups, 34 and 6"

def main(here):
    A, B = rows(here / "A.txt"), rows(here / "B.txt")
    lines, notes = [], []
    for k in A:
        for a, b in SPLIT.items():
            if a in A[k]:
                A[k] = A[k].replace(a, b); notes.append(f"{k}: reader A also allows {a.split('/')[1]} for {b}")
        a = list(tokens(A[k], notes, "A", k))
        b = [t for typ, t in tokens(B[k], notes, "B", k) if typ == "n"]
        na = [t for typ, t in a if typ == "n"]
        assert len(b) == len(na), (k, len(na), len(b))
        it, s = 0, ""
        for typ, t in a:
            if typ == "c":
                s += " " + t + " "; continue
            readings = [t.split("/"), b[it].split("/")]
            alts = list(dict.fromkeys([readings[0][0]] + [x for r in readings for x in r]))
            if readings[0][0] != readings[1][0]:
                notes.append(f"{k} group {it + 1}: A {readings[0][0]}, B {readings[1][0]}")
            s += ("." if s and not s.endswith(" ") else "") + "/".join(alts)
            it += 1
        lines.append(f"{k} | {s.strip()}")
    return lines, notes

if __name__ == "__main__":
    here = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    lines, notes = main(here)
    print("\n".join(lines)); print(); print("\n".join(notes))
