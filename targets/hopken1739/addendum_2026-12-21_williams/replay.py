#!/usr/bin/env python3
"""Replay: decode the clean copy with the frozen and final keys and score both against the gloss of images 248R-253R.
Usage: python3 replay.py   (needs only the files of this folder)"""
import os,random,re
H=os.path.dirname(os.path.abspath(__file__))
def rd(n): return open(os.path.join(H,n),encoding='utf-8').read().rstrip('\n').split('\n')
def key(n): return {r.split('\t')[0]:r.split('\t')[1] for r in rd(n)[1:]}
def nz(s):
    # spelling folds only: accents, u/v/w kept apart from each other except w=v, y/j=i, c/q=k, z=s; doubled letters once
    s=s.lower()
    for a,b in zip('åäöüywcqjéz','aaouivkkies'): s=s.replace(a,b)
    return re.sub(r'(.)\1+',r'\1',re.sub('[^a-z]','',s))
T={}
new=[]
for l in rd('transcription_263_269.txt'):
    n,b=l.split(': ',1);p,_,ln=n.partition('.')
    g=re.findall(r'\b1\d{3}',re.sub(r'\{[^}]*\}','',b))
    if p=='269' or (p=='268R' and int(ln)>=18): new+=g;continue
    T.setdefault(p if p[:3] not in('265','266') else '265-266',[]).extend(g)
G={}
for l in rd('gloss_248R_253R.txt'):
    p,t=l.split(' ',1);p='265-266' if p in('265','266') else p;G[p]=(G.get(p,'')+' '+t).strip()
def lcs(a,b):
    m=len(b);D=[[0]*(m+1) for _ in range(len(a)+1)]
    for i in range(len(a)-1,-1,-1):
        r,d,c=D[i],D[i+1],a[i]
        for j in range(m-1,-1,-1): r[j]=d[j+1]+1 if c==b[j] else (d[j] if d[j]>r[j+1] else r[j+1])
    i=j=0;h=[False]*len(a)
    while i<len(a) and j<m:
        if a[i]==b[j]: h[i]=True;i+=1;j+=1
        elif D[i+1][j]>=D[i][j+1]: i+=1
        else: j+=1
    return h
def score(k):
    m=n=ok=tot=0
    for p,t in T.items():
        s=[];o=[]
        for i,x in enumerate(t):
            for c in k.get(x,''):
                c=nz(c)
                if c and not(s and s[-1]==c): s.append(c);o.append(i)
        g=nz(G[p]);h=lcs(s,g);m+=sum(h);n+=len(g)
        have=[0]*len(t);hit=[0]*len(t)
        for q,i in enumerate(o): have[i]+=1;hit[i]+=h[q]
        ok+=sum(a and a==b for a,b in zip(have,hit));tot+=len(t)
    return m,n,ok,tot
if __name__=='__main__':
    for f in('key_frozen.tsv','key_final.tsv'):
        m,n,ok,tot=score(key(f));print(f'{f}: gloss letters matched {m}/{n} ({m/n:.1%}); groups wholly inside the gloss {ok}/{tot} ({ok/tot:.1%})')
    k=key('key_frozen.tsv');random.seed(1);R=[]
    for _ in range(5):
        v=list(k.values());random.shuffle(v);r=score(dict(zip(k,v)));R.append((r[0]/r[1],r[2]))
    print('frozen key, values shuffled, 5 runs: letters max %.1f%%, groups max %d'%(100*max(r[0] for r in R),max(r[1] for r in R)))
    kf,ko=key('key_final.tsv'),k
    print(f'passage without a gloss (268R.18-269.05): {len(new)} groups, {sum(x in ko for x in new)} in the frozen key, {sum(x in kf for x in new)} in the final key')
    print('  '+'-'.join(kf.get(x,'?') for x in new))
    # a word is exact when the key values of its own groups spell it, after the folds of nz(); the status column of words.tsv is not used
    w=[r.split('\t') for r in rd('words.tsv')[1:]]
    for f in('key_frozen.tsv','key_final.tsv'):
        q=key(f);e=sum(nz(''.join(q.get(x,'') for x in r[2].split()))==nz(r[1]) for r in w);print('%s: words exact %d/%d (%.1f%%)'%(f,e,len(w),100*e/len(w)))
