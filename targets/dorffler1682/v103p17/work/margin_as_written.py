#!/usr/bin/env python3
"""The count with the four marginal groups read where they are written, before the first group of R03.

transcription.txt has them after group 5 of R03, where a hash sign stands above the line. Read in
the order of the page instead, they fall inside "dem" (R02 ends 77 de, R03 begins 53 m), and "de"
and "m" are two words that do not read. This prints that order and its count, and the stricter
count in which the displaced words "von" and "posen" are not counted as read either.

    python3 dorffler-1690/margin_as_written.py
"""
import re
from pathlib import Path
HERE = Path(__file__).parent

key = {}
for name in ("key.tsv", "key-corrections.tsv"):
    for l in (HERE / name).read_text().splitlines():
        if l and not l.startswith("#") and not l.startswith("code\t"):
            p = l.split("\t"); key[p[0]] = p[1]
rows = dict(l.split(" | ", 1) for l in (HERE / "transcription.txt").read_text().splitlines() if l and not l.startswith("#"))
groups = lambda body: [t.split("/")[0] for t in re.split(r"[.\s]+", re.sub(r"\{[^}]*\}", " ", body).strip()) if t]
r3 = groups(rows["R03"])
assert r3[5:9] == ["211", "119", "127", "28"]
rows_as_written = {k: groups(v) for k, v in rows.items()}
rows_as_written["R03"] = r3[5:9] + r3[:5] + r3[9:]
stream = "".join(key[g] for k in sorted(rows_as_written) for g in rows_as_written[k])
words = [w for l in (HERE / "words.txt").read_text().splitlines() if not l.startswith("#") for w in l.split()]
i = words.index("woywoden")
assert words[i - 1] == "dem" and words[i + 1:i + 3] == ["von", "posen"]
as_written = words[:i - 1] + ["?de", "von", "posen", "?m", "woywoden"] + words[i + 3:]
assert "".join(w.lstrip("?") for w in as_written) == stream, "the word list does not match the page order"
holes = sum(w.startswith("?") for w in as_written)
n = len(as_written)
print(f"margin as written: {n - holes} of {n} words ({(n - holes) / n:.1%}), {holes} holes: " + " ".join(as_written[i - 3:i + 6]))
print(f"with von and posen, out of their place in the sentence, not counted as read (CONVENTIONS.md section 7): {n - holes - 2} of {n} ({(n - holes - 2) / n:.1%})")
