#!/usr/bin/env python3
"""python3 decode_letters.py transcription.txt key.tsv [choices.tsv]
Puts the key value in the place of each sign and does nothing else.
~x~ = cancelled by the next sign; {..} = passage cancelled by the clerk; _ = blank; <n> = no proved value."""
import re, sys
sys.stdout.reconfigure(encoding="utf-8", newline="\n")
rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[2], encoding="utf-8")][1:]
KEY = {r[0]: r[1] for r in rows if len(r) > 1}
CHOICE = {}
if len(sys.argv) > 3:
    for l in list(open(sys.argv[3], encoding="utf-8"))[1:]:
        s, v, n, where = l.rstrip("\n").split("\t")
        if v != "open":
            for p in where.split():
                CHOICE[p] = v
live = []  # values still standing, for the cancel and repeat signs
for line in open(sys.argv[1], encoding="utf-8"):
    m = re.match(r"^(\d\d[rv]\d\d)\s+(.*)$", line.strip())
    if not m:
        continue
    out, n = [], 0
    for t in re.findall(r"\[[^\]]*\]|\{[^}]*\}|\S+", m[2]):
        if t[0] in "[{" or t in (",", ".", "./.", "/", "//"):
            out.append(t)
            continue
        q = "?" if t.endswith("?") or t.endswith("?>") else ""
        s = t.lstrip("^").rstrip("?").strip("<>").rstrip("?")
        n += 1
        v = CHOICE.get(f"{m[1]}/{n}", KEY.get(s, f"<{s}>"))
        if v == "(cancels)":
            if live:
                live.pop()
            for k in range(len(out) - 1, -1, -1):
                if out[k][0] not in "~[{}":
                    out[k] = f"~{out[k]}~"
                    break
        elif v == "(repeats)":
            live.append(next((x for x in reversed(live) if x != "_"), "<repeat>"))
            out.append(live[-1] + q)
        elif v.startswith("(opens"):
            out.append("{")
        elif v.startswith("(closes"):
            out.append("}")
        elif v == "(blank)":
            live.append("_")
            out.append("_")
        else:
            live.append(v)
            out.append(v + q)
    print(m[1], " ".join(out))
