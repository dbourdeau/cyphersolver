"""reconcile_L.py: carry the first-pass reading of batch L (gerlach_next/L/reading.md) onto the second-pass decode.

For every word the first pass marked (corrected slip, [?], or slip left as decoded), test whether the second-pass
decode (L_pass2_v31.tsv, key_v3.1 on the image-checked transcription) now gives the intended word on that line
(or run on into the next line). Writes reconcile_L.tsv for review; the reading file is written by make_reading_L.py.
"""
import re, sys
BASE = "/home/claude/gerlach_next/L/reading.md"
P2 = "/home/claude/fr_gerlach/L2/L_pass2_v31.tsv"
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")


def norm(s):
    return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")


dec = {}
for l in open(P2, encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) >= 3:
        dec[(f[0], int(f[1][1:]))] = norm(f[2])

txt = open(BASE, encoding="utf-8").read()
rows = []
for sec in re.split(r"^## p\. ?", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    notes = {}
    for m in re.finditer(r"^(\d+)\. (.*)$", sec, re.M):
        notes[m.group(1)] = m.group(2)
    for m in re.finditer(r"^`(\d+)\.(\d+)` (.*?)\s*$", sec, re.M):
        ln = int(m.group(2))
        for w in m.group(3).split():
            mm = re.match(r"^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)$", w)
            if not mm:
                continue
            word, n = mm.group(1), mm.group(2).translate(SUP)
            note = notes.get(n, "")
            if word.startswith("⟨"):
                kind, target = "corrected", word.strip("⟨⟩")
            elif "[?]" in word:
                kind, target = "nosense", ""
            else:
                kind = "left"
                t = re.search(r"sense probably \*([^*]+)\*", note)
                target = t.group(1) if t else ""
            d = re.search(r"decoded \*([^*]+)\*", note) or re.search(r"^\d+\.\d+ \*([^*]+)\*", note)
            decoded = d.group(1) if d else ""
            here = dec.get((page, ln), "") + dec.get((page, ln + 1), "")
            ok = bool(target) and norm(target) in here
            rows.append((page, ln, word, kind, decoded, target, "resolved" if ok else "open", note))
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write("page\tline\tword_in_pass1\tkind\tdecoded_pass1\ttarget\tpass2\tnote\n")
    for r in rows:
        f.write("\t".join(map(str, r)) + "\n")
print(len(rows), sum(r[6] == "resolved" for r in rows))
