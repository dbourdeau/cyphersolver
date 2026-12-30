"""Known-answer test.  python blind.py wlm.pkl heldout.txt RUN width NC seconds seed
Real period sentences (a book NOT used for the model) are put into a cipher shaped like RUN: same length, numbers without a known value in the
same places, the other numbers get the true value plus wrong ones as in our table, and 1 in 8 known numbers has lost its true value. Then the same search."""
import sys,random,time,difflib
from wbeam import *
from wlm import words
L=W(sys.argv[1]); run,width,NC,secs,seed=sys.argv[3],int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7])
w=[x for x in words(sys.argv[2])]; rnd=random.Random(seed); inv=inventory(); toks=R[run][0]; VAL=[v for v,_ in inv]; t0=time.time()
def cut(s):
    o=[]; i=0
    while i<len(s):
        n=2 if s[i:i+2] in VAL and rnd.random()<.6 else 1; o.append(s[i:i+n]); i+=n
    return o
n=tot=hit=0; rows=[]
while time.time()-t0<secs:
    i=rnd.randrange(5,len(w)-40); ws=[]; k=i
    while len(cut(''.join(ws)))<len(toks): ws.append(w[k]); k+=1
    if '.' in ws or any(x not in L.U for x in ws): continue
    c=cut(''.join(ws))
    if len(c)!=len(toks): continue
    T={}; num=[]
    for j,(t,v) in enumerate(zip(toks,c)):
        if t in table.T:
            d=T.setdefault(t,{}); 
            if rnd.random()>.125: d[v]=.3
        num.append(t)
    for t in T:
        while len(T[t])<len(table.T[t]): T[t].setdefault(rnd.choice(VAL),1.2)
    r=search(L,num,w[i-1] if w[i-1] in L.U else '.',w[k] if w[k] in L.U else '.',width,NC,T,inv)
    if not r: continue
    g=r[0][1].split(); h=sum(b.size for b in difflib.SequenceMatcher(None,ws,g,False).get_matching_blocks()); n+=1; tot+=len(g); hit+=h
    rows.append((round(r[0][0]-(r[1][0] if len(r)>1 else -99),1),h,len(g),' '.join(ws),'->',' '.join(g)))
print(run,'sentences',n,'| words given',tot,'right',hit,'| whole line right',sum(a[3]==a[5] for a in rows))
for a in rows: print('  ',*a)
