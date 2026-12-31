"""Counts the letters of 20 and 23 February 1673 by RULE.md: python3 -B count_words.py. Writes words.tsv (every cipher word: key, clear or hole)
and count_output.txt. Input: ../addition_2026-12-26/transcription.txt (numbers=clear word of the time), ../key.tsv rule, ../addition_2026-12-23/codes.tsv."""
import csv, pathlib, re
H = pathlib.Path(__file__).resolve().parent; T = H.parent
AL = "abcdefghiklmnopqrstuwxyz"
OLD = {r["code"] for r in csv.DictReader(open(T / "addition_2026-12-23" / "codes.tsv", encoding="utf-8"), delimiter="\t")}
dec = lambda cap, x: "".join("~" if "?" in n else AL[(AL.index(cap) + int(n) - 25) % 24] for n in x)
norm = lambda s: re.sub("[^a-z~]", "", s.lower().replace("j", "i").replace("v", "u"))
def dist(a, b):
    d = [[i + j if not i * j else 0 for j in range(len(b) + 1)] for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            d[i][j] = min(d[i-1][j-1] + (a[i-1] != b[j-1]), d[i-1][j] + 1, d[i][j-1] + 1)
    return d[-1][-1]
OTHER = {"heet": "the numbers give another word, heet"}      # RULE.md, point 3
# one sense, written in two ways (RULE.md, point 4): Staete gnall / de Staets gnal; Schwerin / Baron van Schwerin; stilstant / stilstandt; Armee / Armeen
SAME = {"173", "160", "697", "391"}
rows, cap, ref = [], None, None
for l in open(T / "addition_2026-12-26" / "transcription.txt", encoding="utf-8"):
    if l[0] == "#" or not l.strip(): continue
    r, rest = l.rstrip("\n").split(" ", 1)
    if r not in "BC": continue
    if r != ref: ref, cap = r, None
    x, gloss = rest.split("="); x = x.split(); first = ""
    if x[0].isalpha(): first = cap = {"V": "u"}.get(x[0], x[0].lower()); x = x[1:]
    g = gloss.split(" (numbers: ")
    if len(x) == 1 and len(x[0]) == 3: rows.append([r, " ".join(x), "", g[0], "key" if x[0] in OLD else "code"]); continue
    t = first + dec(cap, x)
    rows.append([r, " ".join(x), t, g[0], "letters" if len(g) == 2 or "~" in t else "key"])
glosses = {}
for r in rows:
    if r[4] == "code": glosses.setdefault(r[1], set()).add(norm(r[3]))
two = {c for c, g in glosses.items() if len(g) > 1 and c not in SAME}
cnt = {k: dict(n=0, key=0, clear=0, hole=0) for k in "BC"}; out = ["letter\tnumbers\tkey_gives\tclear_word\tstatus\tnote"]
for r, x, t, g, k in rows:
    note = ""
    if k == "key": s = "key"
    elif k == "code": s = "hole" if x in two or "?" in g else "clear"; note = "code word" + (", two senses" if x in two else "")
    else:
        d = dist(norm(t), norm(g)); s = "clear" if d <= 2 and t not in OTHER and "?" not in g else "hole"; note = OTHER.get(t, f"{d} letter(s) off")
    c = cnt[r]; c["n"] += 1; c[s] += 1; out.append("\t".join([{"B": "20 Feb 1673", "C": "23 Feb 1673"}[r], x, t, g, s, note]))
(H / "words.tsv").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
log = [f"codes with two clear words of different sense: {sorted(two) or 'none'}"]
for k, name in (("B", "20 February 1673"), ("C", "23 February 1673")):
    c = cnt[k]; n = c["n"]; got = c["key"] + c["clear"]
    log.append(f"{name}: {n} cipher words; key alone {c['key']} ({c['key']/n:.3f}); clear word beside the numbers {c['clear']}; holes {c['hole']}; key or clear {got} ({got/n:.3f}); bar {-(-95*n//100)}")
(H / "count_output.txt").write_text("\n".join(log) + "\n", encoding="utf-8", newline="\n"); print("\n".join(log))
