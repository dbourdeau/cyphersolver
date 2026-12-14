#!/usr/bin/env python3
"""Majority text of the two blind readings A and B of image 17 right, and the place of the marginal groups.

Rule, fixed before any decoding: the first reading of a group is the one most readers gave first
(reader A's where they differ); after each / stand all other readings either reader gave. Clear
words are reader A's.

The four groups in the left margin (row M01 of both readers) are put where a sign in the ink puts
them, if both readers, each on their own, name a visible sign between the same two groups; otherwise
before the first group of R03, where they are written. Both readers describe a hash sign above R03
over the gap between its 5th and 6th groups (157 and 215), so PLACE is after group 5 of R03.

    python3 dorffler-1690/blind/consensus.py
"""
import re, sys
from pathlib import Path

PLACE = ("R03", 5)   # the marginal groups follow this group

def rows(path):
    out = {}
    for l in path.read_text().splitlines():
        m = re.match(r"^\s*([RM]\d\d) \| (.*)$", l.rstrip())
        if m and m.group(1) not in out:
            out[m.group(1)] = m.group(2)
    return out

def tokens(body):
    for part in re.split(r"(\{[^}]*\})", body):
        if part.startswith("{"):
            yield "c", part; continue
        for t in re.split(r"[.\s]+", part.strip()):
            if not t:
                continue
            if not re.fullmatch(r"\d+(?:/\d+)*", t):
                raise SystemExit(f"cannot read token {t!r}")
            yield "n", t

def merged(a_body, b_body, k, notes):
    a = list(tokens(a_body)); b = [t for typ, t in tokens(b_body) if typ == "n"]
    assert len(b) == sum(typ == "n" for typ, _ in a), k
    out, it = [], 0
    for typ, t in a:
        if typ == "c":
            out.append(("c", t)); continue
        ra, rb = t.split("/"), b[it].split("/")
        if ra[0] != rb[0]:
            notes.append(f"{k} group {it + 1}: A {ra[0]}, B {rb[0]}")
        out.append(("n", "/".join(dict.fromkeys([ra[0]] + ra + rb)))); it += 1
    return out

def main(here):
    A, B = rows(here / "A.txt"), rows(here / "B.txt")
    notes, lines = [], []
    margin = [t for typ, t in merged(A["M01"], B["M01"], "M01", notes)]
    for k in sorted(k for k in A if k.startswith("R")):
        toks = merged(A[k], B[k], k, notes)
        if k == PLACE[0]:
            n = 0
            for i, (typ, _) in enumerate(toks):
                n += typ == "n"
                if n == PLACE[1]:
                    toks[i + 1:i + 1] = [("n", t) for t in margin]; break
        s = ""
        for typ, t in toks:
            s += (" " + t + " ") if typ == "c" else (("." if s and not s.endswith(" ") else "") + t)
        lines.append(f"{k} | {s.strip()}")
    return lines, notes

if __name__ == "__main__":
    here = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    lines, notes = main(here)
    print("\n".join(lines)); print(); print("\n".join(notes) or "first readings agree at every group")
