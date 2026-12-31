"""Merged copy = tokens agreed by both copyists + the arbiter's decisions. Decodes nothing."""
import sys; sys.path.insert(0,__file__.rsplit("/",1)[0])
from diff import *
import difflib
def raw(f): return {l.split('\t',1)[0]:l.rstrip('\n').split('\t',1)[1] for l in open(f,encoding='utf-8') if '\t' in l}
for L_ in PG:
    dec=dict(l.rstrip("\n").split("\t",1) for l in open(H/f"arb/{L_}/decisions.txt",encoding="utf-8") if "\t" in l); k=0
    for p in PG[L_]:
        s,n,eq=spots(L_,p); o=[]; R=raw(H/f'copies/{L_}A/{p}.txt')
        for L,a,b,seg in s:
            out=[]; clear=re.findall(r'<[^>]*>',R[L])
            for x in seg:
                if x[0]=="=": out+=x[1]; continue
                k+=1; v=dec.pop(f"{L_}-{k:03d}").strip(); out+=[] if v=="(nothing)" else v.split()
            out=[clear.pop(0) if t=='<>' and clear else t for t in out]
            o.append(L+"\t"+" ".join(out))
        q=H/f"copies/final/{L_}{p}.txt"; assert not q.exists(); q.write_text("\n".join(o)+"\n",encoding="utf-8"); print(L_,p,len(o),"lines")
    assert not dec,(L_,dec)
