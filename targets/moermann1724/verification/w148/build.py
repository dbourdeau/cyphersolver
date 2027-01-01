# Builds transcription/w148/ and decryption/w148/ from copies/ and the settled places, and counts the readings.
# Usage, in this folder: python3 -B build.py          (writes the two folders and COUNTS.txt)
import re, os
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(HERE, "..", "..")
rd = lambda f: open(os.path.join(HERE, f), encoding="utf-8").read()
KEY = {c[0]: c[1:] for c in (l.split("\t") for l in rd("key-used.tsv").splitlines()[1:])}
SET = {}
for l in rd("settled-places.tsv").splitlines()[1:]:
    lab, a, b, s, why = l.split("\t"); SET.setdefault(lab, []).append((a, s))
TEXTS = {   # name: (title, pages in reading order)
 "wien148-29mar1724": ("Draft of 29 March 1724 with its postscript (images 018 left, 019)", "018G 019G 019D"),
 "wien148-1apr1724": ("Draft of 1 April 1724 (images 020 right-022 left)", "020D 021G 021D 022G"),
 "wien148-5apr1724": ("Draft of 5 April 1724 (images 023 right, 024 left, 026 right)", "023D 024G 026D"),
 "wien148-8apr1724": ("Draft of 8 April 1724 (images 025 right, 030 left)", "025D 030G"),
 "wien148-loose-au": ("Loose leaf without date (images 031 right, 032 left)", "031D 032G"),
 "wien148-12apr1724": ("Draft of 12 April 1724 (images 036 left, 037 right, 038 left, 040 right, 041 left)", "036G 037D 038G 040D 041G"),
 "wien148-12apr1724-ps": ("Postscript of 12 April 1724 (images 038 right, 039)", "038D 039G 039D"),
 "wien148-19apr1724": ("Draft of 19 April 1724 (images 047 right, 048 left)", "047D 048G"),
 "wien148-22apr1724": ("Draft of 22 April 1724 (image 053)", "053G 053D"),
 "wien148-26apr1724": ("Draft of 26 April 1724 (images 056-061)", "056G 056D 057G 057D 058G 059G 060D 061G"),
 "wien148-10may1724": ("Draft of 10 May 1724 (images 085 right-087 right)", "085D 086G 087D"),
 "wien148-17may1724": ("Draft of 17 May 1724 (images 108 left, 112 left)", "108G 112G"),
 "wien148-30apr1724": ("Rescript of the Elector, Munich, 30 April 1724 (image 064 right); words of the time above the numbers given after =", "064D"),
 "wien148-25mar1725": ("Paper of 25 March 1725 (image 114 right); words of the time above the numbers given after =", "114D")}
W0 = {"barre": "struck", "ajout": "+"}
def line(lab, t):
    for a, s in SET.get(lab, []):
        if a == "-": continue
        assert a in t, (lab, a, t); t = t.replace(a, s, 1)
    return re.sub(r"\[(barre|ajout):", lambda m: f"[{W0[m[1]]}:", t)
def nums(t):    # numbers of the cipher, cancelled ones left out
    t = re.sub(r"\[struck:[^\]]*\]|\{[^}]*\}", " ", t); t = re.sub(r"=\S+", "", t)
    return re.findall(r"(?<![\w.])\d+(?![\w])", t)
def dec(t):
    t = re.sub(r"\[struck:[^\]]*\]", " ", t); out, clear = [], []
    def flush():
        if clear: out.append('"' + " ".join(clear) + '"'); clear.clear()
    for w in t.split():
        m = re.fullmatch(r"(\[\+:)?(\d+)(=\S+)?([\].,:;]*)", w)
        if m and "{" not in w:
            flush(); k = KEY.get(m[2]); out.append(f"<{m[2]}>" if not k else "{" + k[0].replace(" ", "_") + "}" if k[1] == "D" else k[0].replace(" ", "_"))
        else: clear.append(w)
    flush(); return " ".join(out)
L = [l.split(": ", 1) for f in ("C1-b", "C2-b") for l in rd(f"copies/{f}.txt").splitlines() if l and l[0] != "#" and ": " in l]
rep = []; allnum = set()
for name, (title, pages) in TEXTS.items():
    tr = [f"# BayHStA, Gesandtschaft Wien 148. {title}", "# Only the lines around the numbers are copied. Settled from two passes by one agent (see verification/w148/); the lying knot is written 8.", "# [+:...] inserted, [struck:...] cancelled, {n} a plain figure or a number that is not clear; L, R: left and right page of the image."]
    de = ["# Unedited output of the key verification/w148/key-used.tsv. \"clear text\", {value} grade D, <number> without value; syllables are parted by spaces; cancelled numbers left out."]
    N = []
    for p in pages.split():
        q = p[:3] + {"G": "L", "D": "R"}[p[3]]; tr.append(f"\n# image {p[:3]} {'left' if p[3] == 'G' else 'right'}")
        for i, t in L:
            i = i.split("_")[1]
            if not i.startswith(p + "."): continue
            lab = q + i[4:]; t = line(lab, t); tr.append(f"{lab}: {t}"); n = nums(t)
            if n: N += n; de.append(f"{lab}: {dec(t)}")
    for d, x in (("transcription", tr), ("decryption", de)):
        open(os.path.join(T, d, "w148", name + ".txt"), "w", encoding="utf-8", newline="\n").write("\n".join(x) + "\n")
    allnum |= set(N); g = [KEY.get(n, ("", "-"))[1] for n in N]; c = [0] * 4
    f = os.path.join(T, "reading", "w148", name + ".md")
    s = open(f, encoding="utf-8").read().split("\n", 4)[4] if os.path.exists(f) else ""
    for b in re.findall(r"\*\*(.+?)\*\*", s, re.S):
        for w in b.split():
            if re.search(r"\w", w): c[3 if "‹" in w else 2 if "[" in w else 1 if "{" in w else 0] += 1
    rep.append((name, len(N), len(set(N)), sum(x in "ABC" for x in g), g.count("D"), g.count("-"), c))
o = ["numbers: all, distinct, value of grade A-C, grade D, without value | cipher words: all, sure, probable, supplied, open, share sure, with probable (cut, not rounded)"]
def row(n, a, c): k = sum(c) or 1; return f"{n} | {' '.join(map(str, a))} | {k} {' '.join(map(str, c))} {int(1000*c[0]/k)/1000:.3f} {int(1000*(c[0]+c[1])/k)/1000:.3f}"
for n, *a, c in rep: o.append(row(n, a, c))
for lab, R in (("the twelve texts without words above", rep[:12]), ("the two deciphered at the time", rep[12:])):
    o.append(row(lab, (sum(r[1] for r in R), "-", *(sum(r[j] for r in R) for j in (3, 4, 5))), [sum(r[6][j] for r in R) for j in range(4)]))
o.append(f"different numbers: {len(allnum)}; without value: " + " ".join(sorted((n for n in allnum if n not in KEY), key=int)))
open(os.path.join(HERE, "COUNTS.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n"); print("\n".join(o))
