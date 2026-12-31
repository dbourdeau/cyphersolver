"""Counts for readers A, B and their consensus (same word: lower of the two grades; words that differ = not agreed). Rates cut, not rounded."""
import re,sys,pathlib,difflib; sys.path.insert(0,__file__.rsplit("/",1)[0])
from words import words,T,R
H=pathlib.Path(__file__).resolve().parent.parent
def cons(A,B):
    sm=difflib.SequenceMatcher(None,[x[2] for x in A],[x[2] for x in B],False); mt={}
    for i,j,n in sm.get_matching_blocks():
        for k in range(n): mt[i+k]=j+k
    return [((max(x[0],B[mt[i]][0],key=R.get)) if i in mt else "N",x[1] or (i in mt and B[mt[i]][1]),x[2]) for i,x in enumerate(A)]
def f(n,w):
    k={g:sum(x[0]==g for x in w) for g in "SPRN"}; pub=sum(x[0]=="P" and x[1] for x in w); s=k["S"]+k["P"]; t=len(w); nc=[x for x in w if not x[1]]; sc=sum(x[0] in "SP" for x in nc)
    return f'{n}: words {t} | strict (certain) {k["S"]} ({T(k["S"],t)}) | count (certain + probable) {s} ({T(s,t)}), of which {pub} published code words | own guess at a code {k["R"]} | not read or not agreed {k["N"]} | without code words {sc}/{len(nc)} ({T(sc,len(nc))})'
o=[]
for nm,fl in (("171/172, common text","reading"),("158, cipher passages","reading158")):
    A,B=(words(H/f"reading/{r}/{fl}.txt") for r in "AB"); C=cons(A,B)
    o+=[nm,"  "+f("Reader A",A),"  "+f("Reader B",B),"  "+f("Consensus",C),"  Not counted: "+", ".join(("§" if x[1] else "")+x[2]+":"+x[0] for x in C if x[0] in "RN")]
q=H/"COUNT.txt"; assert not q.exists(); q.write_text("\n".join(o)+"\n",encoding="utf-8"); print("\n".join(o))
