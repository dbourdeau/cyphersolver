# -*- coding: utf-8 -*-
"""Blind search: does any passage of the Vulgate stand out as the source of the Alphen text?
Usage: python vulgate_search.py <VulgClementine.txt>    (rapidfuzz, numpy)

Every word start of the Vulgate opens a window (full letters: 40, 72, 120; word initials, and first+last letters: 40, 80).
Score = (LCS - mean LCS of 30 shuffled blades) / sd, per window. The best window of the blade is ranked against the
best windows of 99 other shuffles (p = (1+n>=)/100). Psalm = rank of the best window starting within 12 letters of Ps 143:1.
"""
import random, re, sys
import numpy as np
from rapidfuzz.process import cdist
from rapidfuzz.distance import LCSseq
from psalm_test import TEXTS, norm, words
KEEP = ["alphen_reread","alphen_2014","alphen_face_A","alphen_face_B","pos_paczkow","pos_seewen","pos_levetzow","pos_liuksiala","neg_fyris74","neg_stomer","neg_karlstad"]
lines=[l.rstrip("\n") for l in open(sys.argv[1],encoding="utf8")]
W=[];ref=[];ps=None;book=""
for l in lines:
    if l.startswith("### "): book=l[4:]
    if l.startswith("["):
        r,t=l.split("]",1)
        ws=words(t)
        if ws[:3]==["psalmus","dauid","aduersus"] or ("docet" in ws and "digitos" in ws and "prelium" in ws):
            ps=(len(W),len(W)+len(ws)); print("psalm verse:",book,r[1:],t.strip())
        W+=ws; ref+=[(book,r[1:])]*len(ws)
W=np.array(W,dtype=object);N=len(W);print("words",N)
def stream(kind):
    p=[w if kind=="full" else w[0] if kind=="init" else (w[0]+w[-1] if len(w)>1 else w) for w in W]
    s="".join(p);st=np.concatenate([[0],np.cumsum([len(x) for x in p])[:-1]]);return s,st
for kind,Ls in (("full",(40,72,120)),("init",(40,80)),("ends",(40,80))):
    s,st=stream(kind)
    for L in Ls:
        win=[s[i:i+L] for i in st]
        print(f"\n== {kind} letters, window {L}")
        for name in KEEP:
            t=norm(TEXTS[name]);rng=random.Random(7)
            sh=["".join(rng.sample(t,len(t))) for _ in range(129)]
            Mb=cdist(sh[:30],win,scorer=LCSseq.similarity,workers=4,dtype=np.uint8).astype(np.float32)
            mu=Mb.mean(0);sd=max(1e-6,float(np.sqrt(Mb.var(0).mean())));del Mb
            best=[]
            for k in range(30,129,11):
                M=cdist(sh[k:k+11],win,scorer=LCSseq.similarity,workers=4,dtype=np.uint8)
                best+=[float(((r-mu)/sd).max()) for r in M]
            z=(cdist([t],win,scorer=LCSseq.similarity,workers=4,dtype=np.uint8)[0]-mu)/sd
            j=int(z.argmax());p=(1+sum(b>=z[j]-1e-6 for b in best))/(1+len(best))
            a,b=ps;q=a+int(z[a:b].argmax()); rank=1+int((z>z[q]).sum())
            print(f"{name:15s} best z {z[j]:5.2f}  shuffles' best: median {np.median(best):5.2f} max {max(best):5.2f}  p={p:.2f}  | {ref[j][0]} {ref[j][1]}: {' '.join(W[j:j+12])} | psalm z {z[q]:5.2f} rank {rank} of {N}",flush=True)
