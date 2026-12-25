"""Rigid fit of one held order to one consensus text: no per-column drift; one block of g unknown cells inserted at
position p (0..30) and t unknown cells appended (0..40), complete columnar. Same search with 100 shuffled orders as control.
gapfit.py rec order-name [inverse]"""
import sys,json,random,numpy as np
from numba import njit
SR='C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/wbh_b/order_test/second_reader'
sys.path.insert(0,SR); sys.path.insert(0,SR+'/..')
import run2 as R
M=R.M
@njit(cache=True)
def sc0(s,L,o):
    w=len(o); q=L//w; r=L%w; n=len(s)
    st=np.zeros(w,np.int64); ln=np.zeros(w,np.int64); acc=0
    for i in range(w):
        c=o[i]; l=q+(1 if c<r else 0); st[c]=acc; ln[c]=l; acc+=l
    t=0.
    for c in range(w-1):
        for k in range(ln[c+1]):
            i=st[c]+k; j=st[c+1]+k
            if i<n and j<n: t+=M[s[i],s[j]]
    return t
@njit(cache=True)
def search(s,o):
    n=len(s); best=-1e9; bp=0; bg=0; bt=0
    for g in range(0,31):
        for p in range(0,n+1,3):
            if g==0 and p>0: break
            s2=np.empty(n+g,np.int64); s2[:p]=s[:p]; s2[p:p+g]=26; s2[p+g:]=s[p:]
            for t in range(0,41):
                v=sc0(s2,n+g+t,o)
                if v>best: best=v; bp=p; bg=g; bt=t
    return best,bp,bg,bt
def plain(s,L,o):
    w=len(o); q,r=divmod(L,w); st={}; ln={}; acc=0
    for c in o: l=q+(c<r); st[c]=acc; ln[c]=l; acc+=l
    ch='abcdefghijklmnopqrstuvwxyz.'
    return '\n'.join(''.join(ch[s[st[c]+k]] if st[c]+k<len(s) and k<ln[c] else '' for c in range(w)) for k in range(q+1))
if __name__=='__main__':
    T=json.load(open(__file__.replace('gapfit.py','test_texts.json')))
    rec,name=sys.argv[1],sys.argv[2]
    O=R.harvest(); o=np.array([o for o,n in O.items() if n==name][0])
    s=np.array([ord(z)-97 if 'a'<=z<='z' else 26 for z in T[rec]['text']])
    b=search(s,o); print(rec,name,'best %.1f at p=%d g=%d tail=%d'%b,flush=True)
    rng=random.Random(3); nul=[]
    for j in range(int(sys.argv[3]) if len(sys.argv)>3 else 60):
        oo=list(o); rng.shuffle(oo); nul.append(search(s,np.array(oo))[0])
    nul.sort(); print('control: %d shuffled orders, max %.1f, median %.1f'%(len(nul),nul[-1],nul[len(nul)//2]))
    p,g,t=b[1],b[2],b[3]; s2=np.concatenate([s[:p],np.full(g,26),s[p:]]); print(plain(s2,len(s2)+t,o))
