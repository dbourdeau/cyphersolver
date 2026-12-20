#!/usr/bin/env python3
"""P-MASTER-01 independent check (20 Dec 2026): the published Vals AI Distich rule
(number i of a line -> word n of Proquiritation i -> first letter) on two text witnesses.
Usage (from targets/urquhart): python3 -I distich_two_texts.py [src/maitland1834.txt] [src/reticuli_proquiritations.json]
src/maitland1834.txt is git-ignored: archive.org worksofsirthomas00mait_djvu.txt, SHA-256 334509ec5099252a5d74ab0f91faa1dc958adc233478e38d1a95445f0e570f84.
Prints counts only, plus per-position hit flags."""
import re, sys, json

L1 = [5,3,27,38,32,14,21,8,66,8,70,39,5,9,12,18,2,3,56,5,1,7,3,2,13,19,3,25,9,3,16,6]
L2 = [25,15,13,6,11,20,5,1,2,12,1,20,20,49,20,20,35,33,4,6,8,35,5,38,5,5,18,10,3,11,32,42]  # 1834 p.417: pos 24 = 38
P1 = "OGODUPHOLDKINGCHARLSTHESECONDAND"
P2 = "MAKEHIMTHESUPREMERULEROFTHISLAND"

def paras_1834(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    s = t.index("hexastick")
    s = t.index("\n1.  Seeing", s)
    e = t.index("THE  CYPHRAL  DISTICH")
    chunk = t[s:e]
    chunk = re.sub(r"\n\s*(\d{3}\s+)?PROQUIRITATIONS\.(\s+\d{3})?\s*\n", "\n", chunk)  # running heads
    chunk = chunk.replace("3 1 .", "31.")
    chunk = re.sub(r"-\s*\n\s*", "", chunk)          # end-of-line hyphenation
    parts = re.split(r"\n\s*(\d{1,2})\.\s+", "\n" + chunk)
    out = {}
    for i in range(1, len(parts), 2):
        out[int(parts[i])] = parts[i + 1]
    return out

def words(txt):
    txt = txt.replace("\u2014", " ").replace("--", " ")
    return [w for w in (re.sub(r"[^A-Za-z'\-\[\]]", "", x).strip("[]'-") for x in txt.split()) if w]

def score(paras_words, label):
    hits, flags = 0, []
    for line, P in ((L1, P1), (L2, P2)):
        f = ""
        for i, (n, ch) in enumerate(zip(line, P), start=1):
            w = paras_words.get(i, [])
            ok = len(w) >= n and w[n - 1][0].upper() == ch
            if not ok and len(w) >= n:   # V/U and I/J are one letter in 17th-c. print
                a, b = w[n - 1][0].upper(), ch
                ok = {a, b} in ({"U", "V"}, {"I", "J"})
            hits += ok
            f += "+" if ok else "."
        flags.append(f)
    print(f"{label}: {hits}/64 exact  L1 {flags[0]}  L2 {flags[1]}")
    return hits

if __name__ == "__main__":
    a = sys.argv[1:] + [None, None]
    f34 = a[0] or "src/maitland1834.txt"
    ftcp = a[1] or "src/reticuli_proquiritations.json"
    p34 = paras_1834(f34)
    w34 = {k: words(v) for k, v in p34.items()}
    print("1834 paragraphs found:", len(p34), sorted(p34) == list(range(1, 33)))
    score(w34, "1834 Works pp.412-416 (archive.org OCR, auto-tokenised)")
    tcp = json.load(open(ftcp, encoding="utf-8"))
    wt = {int(k): v["words"] for k, v in tcp.items()}
    score(wt, "EEBO-TCP A64608 (Reticuli tokenisation)")
    print("TCP para 1 starts:", " ".join(wt[1][:6]), "| 1834 para 1 starts:", " ".join(w34[1][:6]))
