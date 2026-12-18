#!/usr/bin/env python3
"""The counts README.md gives beside the headline, and the word split at the page turn.

The page ends inside a word. edges.txt holds the first groups of the next page, read by the same
blind readers and frozen with the page; this checks its hash and prints what the key gives there.
It then recounts words.txt with each thing the headline rests on taken away or given back.

    python3 work/variants.py
"""
import hashlib, json, re
from pathlib import Path
HERE = Path(__file__).parent
EDGES_SHA256 = "5cb85de8e7cfcfce67a125882cb8f4f3c1ba4da0596006a01699c3ffd05cf5da"

assert hashlib.sha256((HERE / "edges.txt").read_bytes()).hexdigest() == EDGES_SHA256, "edges.txt differs from the frozen text"
key = {}
for name in ("key.tsv", "key-corrections.tsv"):
    for l in (HERE / name).read_text().splitlines():
        if l and not l.startswith("#") and not l.startswith("code\t"):
            p = l.split("\t"); key[p[0]] = p[1]
edge = dict(l.split(" | ", 1) for l in (HERE / "edges.txt").read_text().splitlines() if l and not l.startswith("#"))
x1 = [g.split("/")[0] for g in re.split(r"[.\s]+", edge["X1"].strip())]
print("X1, start of the next page:", edge["X1"], "=", "·".join(key.get(g, f"[{g}]") for g in x1))
assert key[x1[0]] == "te" and "/" not in edge["X1"], "the next page is expected to begin te, the end of solte, read alike by both readers"

words = [w for l in (HERE / "words.txt").read_text().splitlines() if not l.startswith("#") for w in l.split()]
assert words[-1] == "sol"
counts = json.loads((HERE / "counts.json").read_text())
bare = lambda w: w.lstrip("?~^")
wt = lambda idx, ekmt=3: sum(ekmt if bare(words[i]) == "ekmt" else 1 for i in idx)
everything = set(range(len(words)))
n = wt(everything)
holes = {i for i, w in enumerate(words) if w[0] in "?^"}
second = {i for i, w in enumerate(words) if w[0] == "^"}
slips = {i for i, w in enumerate(words) if w[0] == "~"}
assert (n, wt(holes), wt(slips), wt(second)) == (counts["cipher_words"], counts["holes"], counts["words_read_only_with_a_slip_edit"], counts["words_read_only_with_a_second_reading"])
at = lambda *ws: {i for i, w in enumerate(words) if bare(w) in ws}
closing = {len(words) - 1}
prav = at("praualiren"); assert len(prav) == 1 and words[min(prav)][0] == "?"
ekmt = at("ekmt"); assert len(ekmt) == 1 and words[min(ekmt)][0] == "?"
line = lambda label, out, ekmt=3: print(f"{label}: {wt(everything, ekmt) - wt(out, ekmt)} of {wt(everything, ekmt)} ({(wt(everything, ekmt) - wt(out, ekmt)) / wt(everything, ekmt):.1%})")
line("as counted (second readings as holes)", holes)
line("the eight second readings counted as read", holes - second)
line("the misplaced E. K. Mt. counted as one word, not three", holes, 1)
line("praualiren counted as read", holes - prav)
host, ris = at("host"), at("ris"); assert len(host) == len(ris) == 1
line("host as a hole", holes | host)
line("host and ris as holes", holes | host | ris)
swapped = at("wieder") | {min(at("wie"))} | at("wird"); assert len(swapped) == 3   # the three words that use 223 or 225
line("223 and 225 as the transcribed key has them", holes | swapped)
print(f"zufolge as two words, as the clerk writes it: {wt(everything) - wt(holes) + 1} of {wt(everything) + 1}")
line("the closing word, ended on the next page, as a hole", holes | closing)
line("no slip counted as read", holes | slips)
line("second readings and praualiren read, E. K. Mt. as one word", holes - second - prav, 1)
