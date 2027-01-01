"""Phrase search for the short unread texts. Each text is decoded with every single table, in six reading orders, and each decode is
compared with the colophon corpus (least number of wrong letters anywhere). Control: the same for 40 shuffles of the text.
usage: phrase_short.py PHRASE_BINARY CORPUS...   (ONLY=text name in the environment runs one text)"""
import random,os
import search as K
from arm_tables import T
TB={'as printed':{},**T}
def rows(s,tag): return [(f'{tag}|{t.replace(" ","_")}|{o.replace(" ","_")}',[m.get(c,c) for c in r]) for t,m in TB.items() for o,r in K.orders(s)]
NS=40
for n,s in K.TX.items():
    if n.startswith('1028') or len(s)<6 or os.environ.get('ONLY',n)!=n: continue
    random.seed(5); W=min(len(s),10); q=rows(s,'real')
    for k in range(NS): x=list(s); random.shuffle(x); q+=rows(''.join(x),f's{k}')
    best={}
    for i,r in K.phrase(q,W).items():
        t=i.split('|')[0]; b,st,at=min(r); m=sum(x for x,_,_ in r)/len(r); best.setdefault(t,[]).append((b,m,i,at))
    w=min(best['real']); lo=min(x[0] for x in best['real']); c=sum(min(x[0] for x in v)<=lo for k,v in best.items() if k!='real')
    mm=min(x[1] for x in best['real']); c2=sum(min(x[1] for x in v)<=mm for k,v in best.items() if k!='real')
    print(f'{n} ({len(s)}), window {W}: least misfit {lo}, shuffles as low {c}/{NS}; best mean {mm:.2f}, shuffles as low {c2}/{NS}; {w[2]} ~ {K.t[max(0,w[3]-6):w[3]+W+6]}',flush=True)
