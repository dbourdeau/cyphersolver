"""Repeats the held-out run from the files of this folder: the first table on lines 28.21-29.05. fold, score, shuffled and test are the functions
of the run (protocol.md); only the reading of the files is new.

  python targets/larrey1748/resolution_1749oct06/rebuilt_key/verification/score.py
"""
import pathlib, random, re

T = pathlib.Path(__file__).resolve().parent.parent
def fold(w):
    w=w.lower().replace('ho: mo:','hoog mogende').replace('voorsz','voorschreven').replace('voorn:','voornoemde')
    w=re.sub('[^a-z]','',w.replace('ù','u')).replace('y','i').replace('j','i').replace('v','u').replace('ae','a')
    return re.sub(r'(.)\1+',r'\1',w)
def isl(g): return g.isdigit() and int(g)<=240
def score(gs,clear,K,detail=False):
    # clear folded; returns matched letters, letters given, groups
    N=len(clear);INF=10**9
    val=[fold(K[g]) if g in K else None for g in gs]
    # cost: unmatched letter of a value 1; clear letter skipped next to a value 1
    D=[0]+[j for j in range(1,N+1)];bt=[]
    for g,v in zip(gs,val):
        E=[INF]*(N+1);b=[0]*(N+1)
        if v is None:
            mx=3 if isl(g) else 24
            for j in range(1,N+1):
                for i in range(max(0,j-mx),j):
                    if D[i]<E[j]:E[j]=D[i];b[j]=i
        else:
            # edit distance by letters, tracking the start
            P=[(D[j],j) for j in range(N+1)]
            for c in v:
                Q=[(P[0][0]+1,P[0][1])]
                for j in range(1,N+1):
                    Q.append(min((P[j-1][0]+(clear[j-1]!=c),P[j-1][1]),(P[j][0]+1,P[j][1]),(Q[j-1][0]+1,Q[j-1][1])))
                P=Q
            for j in range(N+1):E[j],b[j]=P[j]
        bt.append(b);D=E
    j=N;seg=[]
    for b in reversed(bt): seg.append((b[j],j));j=b[j]
    seg=seg[::-1]
    def lcs(a,b):
        L=[0]*(len(b)+1)
        for x in a:
            p=0
            for t,y in enumerate(b,1):
                q=L[t];L[t]=p+1 if x==y else max(L[t],L[t-1]);p=q
        return L[-1]
    m=t=n=w=0;det=[]
    for g,v,(a,c) in zip(gs,val,seg):
        if v is not None:
            z=lcs(v,clear[a:c]);m+=z;t+=len(v);n+=1;w+=v==clear[a:c]
        det.append((g,v,clear[a:c]))
    return m,t,n,w,det
def shuffled(K,r):
    out={}
    for f in (isl,lambda g:not isl(g)):
        k=[g for g in K if f(g)];v=[K[g] for g in k];r.shuffle(v);out.update(zip(k,v))
    return out
def test(gs,clear,K):
    m,t,n,w,det=score(gs,clear,K);r=random.Random(1749)
    c=sorted((lambda s:s[0]/s[1])(score(gs,clear,shuffled(K,r))) for _ in range(200))
    print('groups',len(gs),'valued',n,'letters',m,'/',t,round(m/t,3),'| groups exactly right',w,'/',n,'| shuffled best',round(c[-1],3),'median',round(c[100],3))
    return det


if __name__ == '__main__':
    K = dict(l.split('\t') for l in (T / 'key_frozen_before_test.tsv').read_text(encoding='utf-8').splitlines())
    gs = [g for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l[0] != '#' and l[:5] >= '28.21' for g in l.split()[1:]]
    L = [l.split(' ', 1) for l in (T.parent / '1749oct06_clear_copy.txt').read_text(encoding='utf-8').splitlines() if l[0] in 'LR']
    t = ''.join(x[1] + ('' if x[1][-1] == '\u201e' else ' ') for x in L if x[0] == 'L412.31' or x[0][0] == 'R')
    test(gs, fold(t[t.index('de voorsz'):].replace('\u201e', '')), K)
