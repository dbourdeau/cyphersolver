#!/usr/bin/env python3
"""python3 check_words.py : counts the cipher words of the readings of ff. 25-75 from their markup.
A word (split at spaces and apostrophes; a number for a name counts as one) is whole when it holds no [ ], no * and no
<n>. A passage not read, [... values ...], counts as its letters divided by 4.5, at least one word, none of them whole."""
import re, sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
D = pathlib.Path(__file__).resolve().parent
W = H = 0
for f in ("f25", "f60", "f69", "f74", "f75"):
    t = (D / f"reading_{f}.md").read_text(encoding="utf-8").split("\n## ", 1)[1]
    w = h = 0
    for c in re.findall(r"⟦(.*?)⟧", t, re.S):
        for g in re.findall(r"\[… (.*?) …\]", c):
            n = sum(1 if v[0] == "<" else sum(ch.isalpha() for ch in v.split("/")[0]) for v in g.split())
            k = max(1, round(n / 4.5)); w += k; h += k
        c = re.sub(r"\[… .*? …\]", " ", c)
        c = re.sub(r"\{[^}]*\}", lambda m: "Ж" , c)
        for x in re.findall(r"[^\s'’]+['’]?", c):
            if not re.search(r"[^\W\d_]|<\w+>", x): continue
            w += 1; h += bool(re.search(r"[\[\]*]|<\w+>", x))
    W += w; H += h
    print(f, "cipher words", w, "holes", h, "whole", w - h, round((w - h) / w, 3))
print("all", W, H, round((W - H) / W, 3), "with f. 81v (200 of 218):", W - H + 200, "of", W + 218, round((W - H + 200) / (W + 218), 3))
