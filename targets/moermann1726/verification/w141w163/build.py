# Builds transcription/w141w163/ and decryption/w141w163/ from copies/ and the settled places, and counts the readings.
# Usage, in this folder: python3 -B build.py          (writes the two folders and COUNTS.txt)
import re, os
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(HERE, "..", "..")
rd = lambda f: open(os.path.join(HERE, f), encoding="utf-8").read()
KEY = {c[0]: (c[1], c[2], c[3]) for c in (l.split("\t") for l in rd("key-used.tsv").splitlines()[1:])}
SET = {}
for l in rd("settled-places.tsv").splitlines()[1:]:
    line, a, b, s, why = l.split("\t"); SET.setdefault(line, []).append((a, s))
TEXTS = {   # name: (volume, title, copy files, first and last page in reading order)
 "wien141-1nov1721": ("141", "To Baron Mallknecht, Vienna, 1 November 1721 (images 051 right-053 right; the last page and a half has no numbers and only its first lines are copied)", ["L3-a", "L9-a"], ["051D", "052G", "052D", "053G"]),
 "wien141-8nov1721": ("141", "To Baron Mallknecht, Vienna, 8 November 1721 (images 048 right-050 right)", ["L3-a"], ["048D", "049G", "049D", "050G", "050D"]),
 "wien141-6dec1721": ("141", "To Baron Mallknecht, Vienna, 6 December 1721 (image 042 right; the rest of the letter, in clear, is not copied)", ["L2-a"], ["042D"]),
 "wien141-dec1721-excerpts": ("141", "To Baron Mallknecht, Vienna, December 1721: the lines around the numbers in three letters (images 037 right, 039 right, 041 left)", ["L4-a", "L2-a"], ["037D", "039D", "041G"]),
 "wien141-20dec1721": ("141", "To Baron Mallknecht, Vienna, 20 December 1721 (images 035 left and 036 right, top; image 034 right, in clear, is not copied)", ["L2-a"], ["035G", "036D"]),
 "wien141-dec1721-loose": ("141", "Loose leaf in another hand, no address, no date (images 035 right-036 left)", ["L2-a"], ["035D", "036G"]),
 "wien141-jan1722": ("141", "To Baron Mallknecht, Vienna, January 1722, day struck out (images 032 right-033 right; ends in clear on image 034 left, not copied)", ["L1-a"], ["032D", "033G", "033D"]),
 "wien141-7feb1722": ("141", "To Baron Mallknecht, Vienna, 7 February 1722 (image 028 right; the rest, in clear, images 029 left and right, is not copied)", ["L9-a"], ["028D"]),
 "wien141-oct1721-jan1722-lines": ("141", "To Baron Mallknecht, Vienna: the lines around the numbers in the letters of 29 October 1721 (images 055 left, 056 left) and 28 January 1722 (image 030 right)", ["L9-a"], ["055G", "056G", "030D"]),
 "wien163-2jul1726": ("163", "Count Törring-Jettenbach, Munich, 2 July 1726 (images 005 right-008 right); words of the time above the numbers given after =", ["L8-a", "L6-a"], ["005D", "006G", "006D", "007G", "007D", "008G", "008D"]),
 "wien163-13jul1726": ("163", "To the Elector of Bavaria, Vienna, 13 July 1726 (images 095 right-106 left; of 101 right-103 right only the lines around the numbers, 104 has none; 105 right-106 left are a leaf that belongs after 096 left; 098 right and 099 left are an insertion for page 2)", ["L5-a", "L7-a", "L10-a", "L11-a"], ["095D", "096G", "105D", "106G", "096D", "097G", "097D", "098G", "099D", "100G", "100D", "101G", "101D", "102G", "103D", "105G", "098D", "099G"])}
W0 = {"barre": "struck", "ajout": "+", "marge": "margin"}
def line(lab, t):
    t = re.sub(r"\[marge\]\s*", "[margin] ", t); t = re.sub(r"\[(barre|ajout|marge):", lambda m: f"[{W0[m[1]]}:", t)
    t = re.sub(r"(?<![A-Za-z])[0-9w()/_?=]*[0-9w()/_][0-9w()/_]*(?![A-Za-z])", lambda m: m[0].replace("w", "8") if re.search(r"[0-9]", m[0]) else m[0], t)
    for a, s in SET.get(lab, []):
        assert a in t, (lab, a, t); t = t.replace(a, s, 1)
    return t
def nums(t):    # numbers of the cipher, cancelled ones left out
    t = re.sub(r"\[(?:struck|overwritten):[^\]]*\]|\{[^}]*\}", " ", t); t = re.sub(r"=\S+", "", t)
    return re.findall(r"(?<![\w.])\d+(?![\w])", t)
def dec(t):
    t = re.sub(r"\[struck:[^\]]*\]", " ", t); t = re.sub(r"\[overwritten:(\S+)\]", r"<overwritten_\1>", t); out, clear = [], []
    def flush():
        if clear: out.append('"' + " ".join(clear) + '"'); clear.clear()
    for w in t.split():
        m = re.fullmatch(r"(\[\+:)?(\d+)(=\S+)?([\].,:;?]*)", w)
        if m and "{" not in w:
            flush(); k = KEY.get(m[2]); out.append((f"<{m[2]}>" if not k else "{" + k[0].replace(" ", "_") + "}" if k[1] == "D" else k[0].replace(" ", "_")) + "?" * ("?" in m[4]))
        else: clear.append(w)
    flush(); return " ".join(out)
rep = []; allnum = set(); dag = {}; dag2 = {}
for name, (vol, title, files, pages) in TEXTS.items():
    L = [l.split(": ", 1) for f in files for l in rd(f"copies/{f}.txt").splitlines() if l and l[0] != "#" and ": " in l]
    tr = [f"# BayHStA, Gesandtschaft Wien {vol}. {title}", "# Settled from two copies by one agent (see verification/w141w163/); the lying knot is written 8. [+:...] inserted, [struck:...] cancelled, [margin] ..., {n} date or plain figure, not cipher.", "# L, R: left and right page of the image; m: marginal line."]
    de = ["# Unedited output of the key verification/w141w163/key-used.tsv. \"clear text\", {value} grade D, <number> without value; syllables are parted by spaces; ? after a value: the number is doubtful; cancelled numbers left out."]
    N = []
    for p in pages:
        q = p[:3] + {"G": "L", "D": "R"}[p[3]]; head = f"\n# image {p[:3]} {'left' if p[3] == 'G' else 'right'}"; tr.append(head)
        for i, t in L:
            i = i.split("_")[1]
            if not i.startswith(p + "."): continue
            lab = q + i[4:]; t = line(f"{vol}/{lab}", t); tr.append(f"{lab}: {t}")
            n = nums(t)
            if n: N += n; de.append(f"{lab}: {dec(t)}")
    for d, x in (("transcription", tr), ("decryption", de)):
        open(os.path.join(T, d, "w141w163", name + ".txt"), "w", encoding="utf-8", newline="\n").write("\n".join(x) + "\n")
    allnum |= set(N); g = [KEY.get(n, ("", "-"))[1] for n in N]
    s = open(os.path.join(T, "reading", "w141w163", name + ".md"), encoding="utf-8").read().split("\n", 4)[4]; c = [0] * 4
    for b in re.findall(r"\*\*(.+?)\*\*", s, re.S):
        for w in b.split():
            if re.search(r"\w", w): c[3 if "‹" in w else 2 if "[" in w else 1 if "{" in w else 0] += 1
    rep.append((name, len(N), len(set(N)), sum(x in "ABC" for x in g), g.count("D"), g.count("-"), c)); dag[name] = s.count("}†"); dag2[name] = s.count("}‡")
o = ["numbers: all, distinct, value of grade A-C, grade D, without value | cipher words: all, sure, probable, supplied, open, share sure, with probable (cut, not rounded)"]
def row(n, a, c): k = sum(c); return f"{n} | {' '.join(map(str, a))} | {k} {' '.join(map(str, c))} {int(1000*c[0]/k)/1000:.3f} {int(1000*(c[0]+c[1])/k)/1000:.3f}"
for n, a, b, x, y, z, c in rep: o.append(row(n, (a, b, x, y, z), c))
for n, k in dag.items():
    if k: c = next(r[6] for r in rep if r[0] == n); j = dag2[n]; sh = lambda x: f"{x} of {sum(c)}, {int(1000*x/sum(c))/1000:.3f}"; o.append(f"{n}: if the clear texts of the time are taken, {k} probable words stand in them at their place (†): sure {sh(c[0]+k)}; {j} more have a value that they confirm elsewhere (‡): sure {sh(c[0]+k+j)}")
for lab, pre in (("Wien 141 together", "wien141"), ("Wien 163 together", "wien163")):
    R = [r for r in rep if r[0].startswith(pre)]
    o.append(row(lab, (sum(r[1] for r in R), "-", *(sum(r[j] for r in R) for j in (3, 4, 5))), [sum(r[6][j] for r in R) for j in range(4)]))
o.append("without value: " + " ".join(sorted((n for n in allnum if n not in KEY), key=int)))
open(os.path.join(HERE, "COUNTS.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n"); print("\n".join(o))
