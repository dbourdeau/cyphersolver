import csv,sys
# grade A values from the words written above the numbers, Wien 245 images 110, 111, 252, 254 to 257
A="""18 c|20 e|23 h|32 l|35 o|43 u|48 z|54 c|55 d|59 h|67 l|69 n|70 o|71 p|76 r|82 x|83 y|84 z|110 aff|117 ag|121 ai|125 ala|135 amp|137 an|158 arre|159 arri|174 au|203 ba|224_1 bi|270 cam|283 cav|289 ces|302 cher|302_1 che|303_1 che|305_1 ch|334 conn|367 cu|414 des|432 die|439 din|440 dir|442_1 disg|448_1 do|450 don|451 donn|461 dro|489 elo|548 exc|553_2 ex|554 expo|584 fie|584_1 fi|586_1 fi|587_1 fi|630 gaz|641 gou|661 he|683 je|687_2 il|689_1 im|701 inf|715 invi|717 Jo|725 is|726 it|737 ke|762 li|766 lig|781 lu|802 man|819 me|825 men|841 moi|844 mon|869_1 na|878 ner|878_1 ne|883 no|888 nou|907 oi|918 or|927_1 os|952 parl|953 part|953_1 par|954 pas|973 pers|978 peu|1004 poin|1012 por|1019 pour|1061_1 qu|1070_1 ra|1119 res|1129 ri|1143 ros|1163 sal|1171 sas|1187_1 se|1194 ser|1198 ses|1202_1 se|1214 son|1235 succ|1244_1 sup|1245 sur|1276_1 tes|1277_1 ter|1278_1 tes|1282_1 ti|1285 tir|1323_2 ve|1331 ver|1334 vie|1340 visi|1341 vit|1349 vou|1418_1 am|1433 après|1460 aujourd\u0027hui|1467 aussi|1473_4 autre|1498 bien|1504_1 bon|1524_4 cam|1553_4 com|1604 dans|1610 déjà|1669 encore|1720 fort|1735 garnison|1738 général|1748 grand|1759 guerre|1811 jeunesse|1830 jour|1914_4 mec|1918 même|1926_3 mod|1964_1 no|1983 officier|1995 pays|2008 par|2074 quel|2075 quelle|2079 question|2081_3 quoi|3032 sans|3096 temps|4078 nous avons|4083=2 avoit|4116 ils auront|4125=2 auroit|4162 ayant eu|4176=2 étoit|4182=1 fut|4212 il soit|b13 S.M.J. (the Emperor)|b16 l\u0027Archiduchesse aînée|b17 l\u0027Archiduchesse cadette|b21 la cour de Vienne|b29 le Prince Eugène|b33 le comte de Staremberg|b56 le comte Harrach (viceroy)|J30 les Provinces unies|J85 l\u0027Angleterre|J157 Lorraine|J158 le Duc de Lorraine"""
im={}
for l in open("scratch_gloss.txt",encoding="utf-8"):
    g,v,_=l.split(" | ",2); im[g]=sorted(set(x.split("(")[1][:3] for x in v.split(" ; ")))
k=list(csv.reader(open("verification/key-c24f0cad17f.tsv",encoding="utf-8"),delimiter="\t"))
h,k=k[0],{r[0]:r for r in k[1:]}
new=ch=up=0
for e in A.split("|"):
    g,v=e.split(" ",1); o=k.get(g)
    src="written above the number, Wien 245 image "+", ".join(im[g])
    if o is None: new+=1
    elif o[1]!=v: ch+=1; src+=f" (before: {o[1]}, {o[2]})"; print("changed",g,o[1],"->",v)
    else: up+=1; src+=f" (before: {o[2]})"
    k[g]=[g,v,"A",src]
print("new",new,"changed",ch,"raised",up)
import re
def order(g):
    m=re.search(r"\d+",g); return (not g[0].isdigit(), g if not m else (g[0].lower() if g[0].isalpha() else ""), int(m[0]) if m else 0, g)
with open(sys.argv[1],"w",encoding="utf-8") as f:
    f.write("\t".join(h)+"\n")
    for g in sorted(k,key=order): f.write("\t".join(k[g])+"\n")
