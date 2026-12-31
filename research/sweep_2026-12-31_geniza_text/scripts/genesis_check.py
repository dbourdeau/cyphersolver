import json,re,difflib,sys
sys.path.insert(0,'/home/user/cyphersolver/research/sweep_2026-12-31_geniza_text/scripts')
from hebcipher import dec,FIN
P=json.load(open('atb_mss.json')); n=lambda s:re.sub('[^א-ת]','',s.translate(FIN))
for m in ('990053840340205171','990001504550205171'):
    tot=ok=0; pages=set(); odd=[]; first=last=None; le=0
    for k,L in P.items():
        if not k.startswith(m): continue
        hit=[]
        for i,l in enumerate(L):
            d=n(dec(l.translate(FIN),'atbash'))
            if len(d)<8: continue
            near=[n(x) for x in L[max(0,i-2):i+2] if x!=l]
            r=max([difflib.SequenceMatcher(None,d,y).ratio() for y in near if y] or [0]); hit.append((r,i,l,d))
        g=[h for h in hit if h[0]>=.6]
        if len(g)>=3:
            pages.add(k); ok+=len(g); le+=sum(len(h[3]) for h in g); first=first or k; last=k
            for r,i,l,d in hit:
                if r<.35:
                    pl=max([0]+[difflib.SequenceMatcher(None,n(l),h[3]).ratio() for h in g])
                    if pl<.6: odd.append((k[-22:],i+1,round(r,2),l[:70],d[:70]))
    print(m,'pages',len(pages),'atbash lines',ok,'letters',le,first,last); print(P[first][:2],P[last][:4]); print(len(odd)); [print(*o) for o in odd[:45]]
