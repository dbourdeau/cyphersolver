#!/usr/bin/env python3
"""Majority text of the blind readings of one page: A and B (the whole page), C (the lines where they differed).

Rule, fixed before any decoding (README.md): the first reading of a group is the one most readers gave
first (reader A's where no two agree); after each / stand all other readings any reader gave. Clear
words are reader A's. A number the readers saw struck out is left out. Where the readers count a
different number of groups in a row, the row is taken from the readers who agree on the count and the
odd reading is reported, not merged; with no two agreeing the script stops.

    python3 work/blind/consensus.py      # prints the page rows, then the X rows, then notes
"""
import re
from pathlib import Path

def rows(p):
    out = {}
    if not p.exists():
        return out
    for l in p.read_text().splitlines():
        if l.strip() == "CLERK":
            break
        m = re.match(r"^([RXM]\d\d?) \| (.*)$", l.rstrip())
        if m and m.group(1) not in out:
            out[m.group(1)] = re.sub(r"\[struck [^\]]*\]", " ", m.group(2))
    return out

def tokens(body):
    for part in re.split(r"(\{[^}]*\})", body):
        if part.startswith("{"):
            yield "c", part
        else:
            for t in re.split(r"[.\s:,;]+", part.strip()):
                if re.fullmatch(r"[\d?/]+", t):
                    yield "n", t

def nums(body):
    return [t for typ, t in tokens(body) if typ == "n"]

def main(page):
    R = {n: rows(page / f"{n}.txt") for n in "ABC"}
    A = R["A"]
    lines, notes = [], []
    for k in A:
        have = {n: nums(R[n][k]) for n in "ABC" if k in R[n]}
        counts = {n: len(v) for n, v in have.items()}
        if len(set(counts.values())) > 1:
            by = {}
            for n, c in counts.items():
                by.setdefault(c, []).append(n)
            best = max(by.values(), key=len)
            if len(best) < 2:
                raise SystemExit(f"{k}: no two readers agree on the number of groups {counts}")
            for n in set(have) - set(best):
                notes.append(f"{k}: reader {n} has {counts[n]} groups against {len(have[best[0]])} and is left out of this row: {'.'.join(have[n])}")
                del have[n]
        base = "A" if "A" in have else sorted(have)[0]
        order = [base] + [n for n in "ABC" if n in have and n != base]
        it, s = 0, ""
        for typ, t in tokens(R[base][k]):
            if typ == "c":
                s += " " + t + " "; continue
            readings = [have[n][it].split("/") for n in order]
            firsts = [r[0] for r in readings]
            best = max(dict.fromkeys(firsts), key=lambda v: (firsts.count(v), -firsts.index(v)))
            alts = list(dict.fromkeys([best] + [x for r in readings for x in r]))
            if any("?" in x for x in alts):
                notes.append(f"{k} group {it + 1}: {'/'.join(alts)} (a reader could not read it)")
            s += ("." if s and not s.endswith(" ") else "") + "/".join(alts)
            it += 1
        lines.append(f"{k} | {s.strip()}")
    return lines, notes

if __name__ == "__main__":
    lines, notes = main(Path(__file__).parent)
    print("\n".join(l for l in lines if l[0] in "RM")); print()
    print("\n".join(l for l in lines if l.startswith("X"))); print(); print("\n".join(notes))
