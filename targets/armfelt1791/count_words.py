#!/usr/bin/env python3
"""Counts the cipher words of the letter of 29 July 1791 by the source of their values (maintainers, 26 Dec 2026).

sure      every group has a value in key_v2.tsv that is attested outside this letter (T1, T2, Aachen), or that
          a gloss or the second copy in nagarajan/values_21jun1791.tsv supports (OUTSIDE below)
probable  at least one group has the source "v834-835" only
open      a group without a value
WORDS gives the number of groups of each word, run by run; "+" goes on with the last word of the run before.
Writes words_v2.tsv; --check compares.   python count_words.py [--check]
"""
import sys
import verify_replay as v

OUTSIDE = {"562", "739", "746", "9004", "488"}  # 435 (arange) is not counted: the scorer calls it a miss
WORDS = """v834R.04:1
v834R.09:1 3
v834R.10:1
v834R.10:3 5
v834R.11:1 1
v834R.12:5 1 3
v834R.12:5 1 1
v834R.13:+4
v834R.14:4 1 3
v834R.16:1 1 3
v834R.18:2 1 3
v834R.19:4
v834R.19:3 1
v834R.20:1 3
v834R.21:1 5
v834R.21:4 1 1
v834R.22:+2
v834R.22:2 3
v834R.22:4
v834R.23:1 4
v835.01:1 1
v835.01:1 1 4
v835.02:3 5 4
v835.02:1
v835.03:6
v835.03:2
v835.03:1 2
v835.04:+3
v835.04:4
v835.05:4 4
v835.05:4
v835.06:+1
v835.06:1 3
v835.07:1 1 1 1
v835.07:5
v835.09:6 1 1 1
v835.09:2 +1
v835.10:+2 1 1 1
v835.10:4 1
v835.11:4 1
v835.11:4
v835.12:1 1
v835.12:5
v835.12:1
v835.12:1 2
v835.13:3
v835.13:6
v835.13:1
v835.14:3"""


def main():
    src = {}
    for l in (v.HERE / "key_v2.tsv").read_text(encoding="utf-8").splitlines():
        if l and not l.startswith("#"):
            a = l.split("\t")
            src[a[0]] = a[1:]
    only = {c for c, x in src.items() if x[1] == "v834-835"}
    rows = [l.split("|") for l in (v.HERE / "transcription_v834-835_adjudicated.txt").read_text(encoding="utf-8").splitlines()
            if "|" in l and not l.startswith("#")]
    pats = [l.split(":") for l in WORDS.splitlines()]
    assert len(pats) == len(rows)
    words = []
    for (rid, pat), row in zip(pats, rows):
        assert rid == row[0].strip()
        g, i = v.segment(row[2].strip()), 0
        for p in pat.split():
            part = g[i:i + int(p)]
            i += int(p)
            if p[0] == "+":
                words[-1][1].extend(part)
            else:
                words.append((rid, part))
        assert i == len(g), rid
    out, n = ["# run\tgroups\tvalues\tstate\tcodes known from this letter only"], {"sure": 0, "probable": 0, "open": 0}
    for rid, g in words:
        weak = [c for c in g if c in only - OUTSIDE]
        s = "open" if any(c not in src for c in g) else "probable" if weak else "sure"
        n[s] += 1
        out.append("\t".join([rid, " ".join(g), " ".join(src.get(c, ["[" + c + "]"])[0] for c in g), s, " ".join(weak)]))
    t = len(words)
    out.append(f"# {t} words: {n['sure']} sure ({n['sure']/t:.1%}), {n['probable']} probable, {n['open']} open; codes known from this letter only: {len(only)}, of which {len(only & OUTSIDE)} now supported outside it")
    text, p = "\n".join(out) + "\n", v.HERE / "words_v2.tsv"
    if "--check" in sys.argv:
        ok = p.read_text(encoding="utf-8") == text
        print("OK" if ok else "DIFFERS", out[-1])
        return 0 if ok else 1
    p.write_text(text, encoding="utf-8", newline="\n")
    print(out[-1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
