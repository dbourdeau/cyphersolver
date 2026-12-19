#!/usr/bin/env python3
"""Majority text of the blind readings A, B (the whole page) and C (the lines where A and B differed).

Rule, fixed before any decoding: the first reading of a group is the one most readers gave first
(reader A's where no two agree); after each / stand all other readings any reader gave. Clear words
are reader A's. A number the readers saw struck out is left out. Rows R01-R27 are the page; X0 (the
end of the last line of the facing page) and X1 (the start of the next page) go to edges.txt.
    python3 work/blind/consensus.py          # prints both texts
"""
import re
from pathlib import Path
HERE = Path(__file__).parent

def rows(name):
    out = {}
    p = HERE / name
    if not p.exists():
        return out
    for l in p.read_text().splitlines():
        if l.strip() == "CLERK":
            break
        m = re.match(r"^([RX]\d\d?) \| (.*)$", l.rstrip())
        if m and m.group(1) not in out:
            out[m.group(1)] = re.sub(r"\[struck [^\]]*\]", " ", m.group(2))
    return out

def tokens(body):
    for part in re.split(r"(\{[^}]*\})", body):
        if part.startswith("{"):
            yield "c", part
        else:
            for t in re.split(r"[.\s:,]+", part.strip()):
                if re.fullmatch(r"[\d?/]+", t):
                    yield "n", t

def main():
    A, B, C = rows("A.txt"), rows("B.txt"), rows("C.txt")
    lines, notes = [], []
    for k in A:
        a = list(tokens(A[k]))
        others = [[t for typ, t in tokens(R[k]) if typ == "n"] for R in (B, C) if k in R]
        na = [t for typ, t in a if typ == "n"]
        assert all(len(o) == len(na) for o in others), (k, len(na), [len(o) for o in others])
        it, s = 0, ""
        for typ, t in a:
            if typ == "c":
                s += " " + t + " "; continue
            readings = [t.split("/")] + [o[it].split("/") for o in others]
            firsts = [r[0] for r in readings]
            best = max(dict.fromkeys(firsts), key=lambda v: (firsts.count(v), -firsts.index(v)))
            alts = list(dict.fromkeys([best] + [x for r in readings for x in r]))
            if any("?" in x for x in alts):
                notes.append(f"{k} group {it + 1}: {'/'.join(alts)} (digits may be hidden at the fold)")
            s += ("." if s and not s.endswith(" ") else "") + "/".join(alts)
            it += 1
        lines.append(f"{k} | {s.strip()}")
    return lines, notes

if __name__ == "__main__":
    lines, notes = main()
    print("\n".join(l for l in lines if l.startswith("R"))); print()
    print("\n".join(l for l in lines if l.startswith("X"))); print(); print("\n".join(notes))
