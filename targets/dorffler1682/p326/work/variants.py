#!/usr/bin/env python3
"""The counts README.md gives beside the headline, and the two words split at the page turns.

The page begins inside a word and ends inside one. edges.txt holds the groups that carry the other
halves (the end of the last line of the facing page, the start of the next page), read by the same
blind readers and frozen with the page; this checks its hash and prints what the key gives there.
It then recounts words.txt with each thing the headline rests on taken away, one at a time and all
together.

    python3 work/variants.py
"""
import hashlib, json, re
from pathlib import Path
HERE = Path(__file__).parent
EDGES_SHA256 = "525d80cf94ab89fea65479d352df07449275634c73fac92c98c198ad5efed139"

assert hashlib.sha256((HERE / "edges.txt").read_bytes()).hexdigest() == EDGES_SHA256, "edges.txt differs from the frozen text"
key = {}
for name in ("key.tsv", "key-corrections.tsv"):
    for l in (HERE / name).read_text().splitlines():
        if l and not l.startswith("#") and not l.startswith("code\t"):
            p = l.split("\t"); key[p[0]] = p[1]
edge = dict(l.split(" | ", 1) for l in (HERE / "edges.txt").read_text().splitlines() if l and not l.startswith("#"))
x0, x1 = (re.split(r"[.\s]+", edge[k].strip()) for k in ("X0", "X1"))
show = lambda gs: "·".join(key.get(g, f"[{g}]") for g in gs)
print("X0, end of the facing page:", ".".join(x0), "=", show(x0))
print("X1, start of the next page:", ".".join(x1), "=", show(x1))
assert "?" in x0[-1] and x0[-1].startswith("9"), "the group before the page is expected to be cut by the fold"
assert key[x1[0]] == "n", "the next page is expected to begin with the n of ablauffen"

words = [w for l in (HERE / "words.txt").read_text().splitlines() if not l.startswith("#") for w in l.split()]
assert words[0] == "?use" and words[-1] == "~ablauffe"
counts = json.loads((HERE / "counts.json").read_text())
n = len(words)
holes = {i for i, w in enumerate(words) if w[0] == "?"}
slips = {i for i, w in enumerate(words) if w[0] == "~"}
assert (n, len(holes), len(slips)) == (counts["cipher_words"], counts["holes"], counts["words_read_only_with_a_slip_edit"])
at = lambda *ws: {i for i, w in enumerate(words) if w.lstrip("?~") in ws}
closing = {n - 1}
weil = at("weil"); assert len(weil) == 1
habit = at("desssen", "ambassadur"); assert len(habit) == 2
print_only = at("afaire", "schazmeister"); assert len(print_only) == 3
wie = at("wie"); assert len(wie) == 2          # 223, wir in key.tsv before key-corrections.tsv
line = lambda label, out: print(f"{label}: {n - len(out)} of {n} ({(n - len(out)) / n:.1%})")
line("as counted", holes)
line("no slip counted as read", holes | slips)
line("the closing word, ended on the next page, as a hole", holes | closing)
line("weil (a reader's second reading) as a hole", holes | weil)
line("desssen and ambassadur as holes", holes | habit)
line("afaire and schazmeister (twice) as holes", holes | print_only)
line("all five of those spellings as holes", holes | habit | print_only)
line("those five and no slip counted as read", holes | habit | print_only | slips)
line("with the key file as it stands (223 wir)", holes | wie)
line("all of these together", holes | slips | closing | weil | habit | print_only | wie)
