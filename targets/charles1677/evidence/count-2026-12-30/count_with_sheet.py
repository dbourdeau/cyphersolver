"""Count the cipher words of charles1677 with the key alone and with the sheet.

Usage: python3 -B count_with_sheet.py TARGET_DIR > words.tsv
Reads transcription_charles1677.tsv, key.tsv and the word list of
scripts/slip_full.txt (the cipher's own wording, used only to cut words).
The words the sheet has come from scripts/slip.txt, never from slip_full.txt.
"""
import collections
import difflib
import re
import sys

T = sys.argv[1]


def norm(s):
    return re.sub("[^a-z]", "", s.lower().replace("v", "u").replace("j", "i"))


def segments(path):
    out = collections.OrderedDict()
    for line in open(path, encoding="utf-8"):
        if not line.startswith("#"):
            seg, text = line.rstrip("\n").split("\t")
            out[seg] = text.split()
    return out


key = {}
for line in open(T + "/key.tsv", encoding="utf-8"):
    f = line.rstrip("\n").split("\t")
    if f[0].isdigit():
        key[f[0]] = ("" if f[1] == "(null)" else f[1], int(f[3]))

cipher = collections.OrderedDict()
for line in open(T + "/transcription_charles1677.tsv", encoding="utf-8"):
    f = line.rstrip("\n").split("\t")
    if line.startswith("#") or f[0] == "segment":
        continue
    cipher.setdefault(f[0], []).extend(
        g.rstrip("?") for g in f[2].split(".") if g != "&")

words = segments(T + "/scripts/slip_full.txt")
sheet = segments(T + "/scripts/slip.txt")
words["P7"].remove("et")  # a clear ampersand in the document
# The sheet has "speciali", without -que (image; see NOTES.md).
sheet["P8"] = ["speciali" if w == "specialique" else w for w in sheet["P8"]]

# Holes of the target's own count (87 of 93, 27 Dec 2026): segment, word, occurrence.
HOLES = {("P1", "Superioris", 1), ("P1", "Superioris", 2), ("P1", "Inferioris", 2),
         ("P1", "Sclavonicae", 1), ("P7", "penitus", 1)}

print("segment\tn\tword\tkey_alone\tkey_values_seen_twice\ttarget_count\ton_sheet\twith_sheet")
tot = collections.Counter()
for seg, ws in words.items():
    out, agree = "", []
    for g in cipher[seg]:
        v, a = key[g]
        out += norm(v)
        agree += [a] * len(norm(v))
    ref = "".join(norm(w) for w in ws)
    hit = {}
    for i, j, n in difflib.SequenceMatcher(None, ref, out, autojunk=False).get_matching_blocks():
        for k in range(n):
            hit[i + k] = j + k
    on = {}
    for i, j, n in difflib.SequenceMatcher(
            None, [norm(w) for w in ws], [norm(w) for w in sheet[seg]], autojunk=False).get_matching_blocks():
        for k in range(n):
            on[i + k] = True
    p, seen = 0, collections.Counter()
    for n, w in enumerate(ws):
        idx = [hit.get(x) for x in range(p, p + len(norm(w)))]
        p += len(norm(w))
        seen[w] += 1
        a1 = None not in idx and idx[-1] - idx[0] == len(idx) - 1
        a2 = a1 and all(agree[x] >= 2 for x in idx)
        b = (seg, w, seen[w]) not in HOLES
        s = n in on or (seg == "P8" and w == "specialique")
        c = b or s
        for name, ok in (("a1", a1), ("a2", a2), ("b", b), ("sheet", s), ("c", c)):
            tot[name] += ok
        tot["n"] += 1
        print(seg, n + 1, w, *("yes" if x else "no" for x in (a1, a2, b, s, c)), sep="\t")
print("P8a", 1, "185.445", *["no"] * 5, sep="\t")
tot["n"] += 1
print("#", dict(tot))
