#!/usr/bin/env python3
"""Value-by-value comparison of the Carte 194 table with what was already public. Writes comparison.tsv."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.dont_write_bytecode = True
from keys import K118_LET, K118_NULLS
def P(s): return dict(x.split("=", 1) for x in s.split("; "))
# Words given beside a group in Tomokiyo, "King Charles I's Ciphers" (read 23 December 2026).
TOMOKIYO = P("106=army; 241=King; 261=Lord; 354=Prince Rupert; 384=treate; 421=will; a1=&; a4=be; b1=but; c2=doe; c4=for; c5=a, for; e2=hath; e3=her; e5=in; f1=is; f2=it; k1=of; k5=put; n1=to; n3=the; n4=this; p5=with")
# Lois Newby's reconstructed table for Folger X.c.125 (10 December 2026).
NEWBY = P("a1=and; a2=are; a4=be; b1=but; a5=by; b2=can; c2=do; c5=for; e1=have; d4=he; e4=if; e5=in; f1=is; f2=it; 224=know; h1=no; h3=now; k1=of; k2=on; k4=or; m3=she; 02=so; m2=so; n2=that; n3=the; n4=this; n1=to; p6=which; o3=will; p3=with; p5=with; 425=your; 130=council; 241=King; 214=horse; 106=army; 223=Marquess of Hertford; 357=rebel; 186=force; 339=quarters; 354=Prince Rupert")
NEWBY_LET = "71=t"
# Period glosses: Carte 1739 I pp. 91, 94-95 (26 September 1645). HMC First Report 1870 pp. 5-6 (25 June 1644).
CARTE = P("n3=the; p5=with; e5=in; k1=of; 241=King; 160=English; 181=forces; a1=and; 379=Scotland; n1=to; f1=is; f2=it; e3=her(e); c4=for; 418=Chester")
HMC = P("b1=but; n1=to; 354=Rp, P. R.; k1=of; c5=for, a; 106=army; k5=put; a4=be; e5=in; 384=treate; a1=&; 261=Ld; f1=is; 241=King; e2=hath; n3=the; c2=doe; o3=will (printed 03); k2=in l:; 421=will; p5=with; n4=this; 100=Army")
rows = [l.split("\t") for l in (HERE / "key_carte194.tsv").read_text(encoding="utf-8").splitlines()[4:]]
key = {g: (k, v) for g, k, v in rows}
f = lambda s: s.replace("j", "i").replace("v", "u")
let = {g: v for g, (k, v) in key.items() if k == "letter"}
same = sum(f(let[str(n)]) == f(c) for n, c in K118_LET.items())
print(f"letters: {same} of {len(let)} equal to key 118 (keys.py, R8655)")
print(f"nulls: {sum(key[str(n)][0] == 'null' for n in K118_NULLS)} of {len(K118_NULLS)} equal")
src = {"tomokiyo": TOMOKIYO, "newby": NEWBY, "carte1739": CARTE, "hmc1870": HMC}
allg = [g for g, (k, v) in key.items() if k in ("word", "blank")] + sorted({g for s in src.values() for g in s} - set(key))
new = known = 0
with open(HERE / "comparison.tsv", "w", encoding="utf-8") as o:
    o.write("group\tcarte194\t" + "\t".join(src) + "\n")
    for g in allg:
        k, v = key.get(g, ("absent", ""))
        vals = [s.get(g, "") for s in src.values()]
        if k == "word":
            if any(vals): known += 1
            else: new += 1
        o.write("\t".join([g, v if k == "word" else f"({k})"] + [x or "-" for x in vals]) + "\n")
print(f"words in Carte 194: {known + new}. Group already given a value in one of the four sources: {known}. Not in them: {new}")
bands = dict(a=(91,107),b=(109,122),c=(123,141),d=(142,158),e=(159,175),f=(176,192),g=(193,205),h=(209,224),i=(225,239),k=(241,249),l=(257,272),m=(273,288),n=(289,303),o=(304,316),p=(317,333),q=(334,343),r=(344,361),s=(362,379),t=(380,393),v=(394,408),w=(409,422),y=(423,430),z=(431,434))
num = [(int(g), v) for g, (k, v) in key.items() if k == "word" and g.isdigit()]
out = []
for n, v in num:
    w = re.sub(r"^(the) ", "", v.lower())
    b = next((l for l, (x, y) in bands.items() if x <= n <= y), None)
    if b != f(w[0]) and b != w[0]: out.append((n, v, b))
print(f"numbered words in the initial band noted for R8655: {len(num) - len(out)} of {len(num)}. Outside: {out}")
