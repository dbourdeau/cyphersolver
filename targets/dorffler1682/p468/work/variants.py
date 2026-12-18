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
EDGES_SHA256 = "8f06ec86d61214918a71c207a41b197f3fed616e032338ffca62086684aa9ca1"

assert hashlib.sha256((HERE / "edges.txt").read_bytes()).hexdigest() == EDGES_SHA256, "edges.txt differs from the frozen text"
key = {}
for name in ("key.tsv", "key-corrections.tsv"):
    for l in (HERE / name).read_text().splitlines():
        if l and not l.startswith("#") and not l.startswith("code\t"):
            p = l.split("\t"); key[p[0]] = p[1]
edge = dict(l.split(" | ", 1) for l in (HERE / "edges.txt").read_text().splitlines() if l and not l.startswith("#"))
x1 = [g.split("/")[0] for g in re.split(r"[.\s]+", edge["X1"].strip())]
print("X1, start of the next page:", edge["X1"], "=", "·".join(key.get(g, f"[{g}]") for g in x1))
assert [key[g] for g in x1[:2]] == ["ge", "o"], "the next page is expected to begin ge-o, where Vermögen wants ge-n"

words = [w for l in (HERE / "words.txt").read_text().splitlines() if not l.startswith("#") for w in l.split()]
assert words[-1] == "?vermo"
counts = json.loads((HERE / "counts.json").read_text())
n = len(words)
holes = {i for i, w in enumerate(words) if w[0] in "?^"}
second = {i for i, w in enumerate(words) if w[0] == "^"}
slips = {i for i, w in enumerate(words) if w[0] == "~"}
assert (n, len(holes), len(slips), len(second)) == (counts["cipher_words"], counts["holes"], counts["words_read_only_with_a_slip_edit"], counts["words_read_only_with_a_second_reading"])
at = lambda *ws: {i for i, w in enumerate(words) if w.lstrip("?~^") in ws}
gantlich = at("gantlich"); assert len(gantlich) == 1
verschus = at("verschus"); assert len(verschus) == 1
assert all(len(at(x)) == 1 for x in ("desssen", "besagtem", "wie", "mitteln", "welchergestalt"))
line = lambda label, out: print(f"{label}: {n - len(out)} of {n} ({(n - len(out)) / n:.1%})")
line("as counted (second readings as holes)", holes)
line("the seven second readings counted as read", holes - second)
line("second readings and gantlich counted as read", holes - second - gantlich)
line("verschus as a hole", holes | verschus)
line("no slip counted as read", holes | slips)
line("desssen as a hole", holes | at("desssen"))
line("besagtem as a hole (reader B could not read one digit of it)", holes | at("besagtem"))
line("223 as the transcribed key has it (wir): wie as a hole", holes | {min(at("wie"))})
print(f"gedied mitteln as one word, as a reviewer reads the clerk: {n - len(holes) - 1} of {n - 1}")
print(f"welchergestalt as two words, as the clerk writes it: {n - len(holes) + 1} of {n + 1}")
