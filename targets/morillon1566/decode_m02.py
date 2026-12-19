"""python3 -I decode_m02.py K0.tsv transcr.txt : décodage mécanique lettre à lettre"""
import sys
K={}
for l in open(sys.argv[1]):
    if l.startswith("#") or "\t" not in l: continue
    k,v=l.rstrip("\n").split("\t")[:2]
    if len(v)==1 and v.isalpha() and k not in K: K[k]=v
for l in open(sys.argv[2]):
    if l.startswith("#") or "\t" not in l: continue
    s,ctx,t=l.rstrip("\n").split("\t")
    print(s,"".join("|" if x=="|" else K.get(x,"?") for x in t.split()))
