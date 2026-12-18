#!/usr/bin/env python3
"""The counts README.md gives beside the headline, and the two words split at the page turns.

The page begins inside a word and ends inside one. edges.txt holds the groups that carry the other
halves (the end of the last line of the facing page, the start of the next page), read by the same
blind readers and frozen with the page; this checks its hash and prints what the key gives there.
It then recounts words.txt with each thing the headline rests on taken away or given back.

    python3 work/variants.py
"""
import hashlib, json, re
from pathlib import Path
HERE = Path(__file__).parent
EDGES_SHA256 = "58faad8f2331cb43d2cbfcc2d09a6c83f4e9f0a0155719bf8bc75560ad8967b1"

assert hashlib.sha256((HERE / "edges.txt").read_bytes()).hexdigest() == EDGES_SHA256, "edges.txt differs from the frozen text"
key = {}
for name in ("key.tsv", "key-corrections.tsv"):
    for l in (HERE / name).read_text().splitlines():
        if l and not l.startswith("#") and not l.startswith("code\t"):
            p = l.split("\t"); key[p[0]] = p[1]
edge = dict(l.split(" | ", 1) for l in (HERE / "edges.txt").read_text().splitlines() if l and not l.startswith("#"))
x0, x1 = ([g.split("/")[0] for g in re.split(r"[.\s]+", edge[k].strip())] for k in ("X0", "X1"))
show = lambda gs: "·".join(key.get(g, f"[{g}]") for g in gs)
print("X0, end of the facing page:", edge["X0"], "=", show(x0))
print("X1, start of the next page:", edge["X1"], "=", show(x1))
assert key[x0[-1]] == "le", "the facing page is expected to end le, where ledigen wants le-di"
assert [key[g] for g in x1[:2]] == ["se", "s"] and "/" not in edge["X1"], "the next page is expected to begin se-s, the end of dieses, read alike by both readers"

words = [w for l in (HERE / "words.txt").read_text().splitlines() if not l.startswith("#") for w in l.split()]
assert words[0] == "?gen" and words[-1] == "die"
counts = json.loads((HERE / "counts.json").read_text())
n = len(words) + 2 * sum(w.lstrip("?~^") == "ekmt" for w in words)   # E. K. Mt. is three words
wt = lambda idx: sum(3 if words[i].lstrip("?~^") == "ekmt" else 1 for i in idx)
holes = {i for i, w in enumerate(words) if w[0] in "?^"}
second = {i for i, w in enumerate(words) if w[0] == "^"}
slips = {i for i, w in enumerate(words) if w[0] == "~"}
assert (n, wt(holes), wt(slips), wt(second)) == (counts["cipher_words"], counts["holes"], counts["words_read_only_with_a_slip_edit"], counts["words_read_only_with_a_second_reading"])
at = lambda *ws: {i for i, w in enumerate(words) if w.lstrip("?~^") in ws}
closing = {len(words) - 1}
spell = at("hete", "verhutten", "euserst"); assert len(spell) == 3
line = lambda label, out: print(f"{label}: {n - wt(out)} of {n} ({(n - wt(out)) / n:.1%})")
line("as counted (second readings as holes)", holes)
line("the four second readings counted as read", holes - second)
line("the closing word, ended on the next page, as a hole", holes | closing)
line("hete as a hole", holes | at("hete"))
line("hete, verhutten and euserst as holes", holes | spell)
divided = at("methode", "verantworten", "wolte"); assert len(divided) == 3 and divided <= slips   # two reviewing models disagree on the digit
line("the three slips the reviewers are divided on as holes", holes | divided)
line("no slip counted as read", holes | slips)
line("second readings read, no slip counted as read", (holes - second) | slips)
line("all of these against the page", holes | slips | closing | spell)
halves = at("mahls", "kosten", "aufzu") | {min(at("der"))}  # parts of words finished in clear; "der" of dergleichen is the first der on the page
print(f"without the four parts of words finished in clear: {n - wt(holes) - wt(halves - holes)} of {n - wt(halves)}")
