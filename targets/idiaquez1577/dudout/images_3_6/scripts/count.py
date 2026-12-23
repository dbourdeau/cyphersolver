"""Align the words of words.txt with the signs and class them.
S = the frozen key alone gives the word; R = it needs one of the five sign rules; P = {probable}; H = hole; C = code group."""
import re,sys,unicodedata,collections
from decode import *
def n(s):
    s=unicodedata.normalize('NFD',s.lower()); s=re.sub(r'[^a-z?\[\]†0-9]','',s.replace('v','u').replace('j','i').replace('y','i'))
    return re.sub(r'(.)\1+',r'\1',s.replace('quu','qu'))
k=load('../../key_frozen.tsv'); T=[(a,x) for a,t in lines('transcription_images_3_6.txt') for x in t if x not in('/','/?')]
D0=[tok(x,k,False) for _,x in T]; D1=[tok(x,k,True) for _,x in T]
WD=[w for w in open('words.txt',encoding='utf-8').read().split() if w!='/']
i=0; out=[]
for j,w in enumerate(WD):
    if w.startswith('['):
        kind='C' if w=='[V.Md.]' else 'H'; out.append((T[i][0],w,T[i][1],D0[i],D1[i],kind)); i+=1; continue
    pr=w[0]=='{'; t=n(w.strip('{}')); best=None
    for m in range(1,16):
        r=''.join(D1[i:i+m])
        if n(r)==t:
            best=m
            while i+best<len(T) and D1[i+best]=='': best+=1   # a cancelled sign stays with the word before it
            break
    kind=None
    if best is None:
        tgt=n(WD[j+1].strip('{}')) if j+1<len(WD) else ''
        for m in range(1,16):               # repaired word: resynchronise on the next word
            if any(n(''.join(D1[i+m:i+m+q]))==tgt for q in range(1,16)) and abs(len(n(''.join(D1[i:i+m])))-len(t))<=2: best=m; break
        kind='P'
        if best is None: print('BLOCAGE',j,w,T[i:i+8],D1[i:i+8]); break
    d0=''.join(D0[i:i+best]);
    kind='P' if pr else kind or ('S' if n(d0)==t else 'R')
    out.append((T[i][0],w,' '.join(x for _,x in T[i:i+best]),d0,''.join(D1[i:i+best]),kind)); i+=best
c=collections.Counter(o[-1] for o in out); N=len(out)
open('words.tsv','w',encoding='utf-8').write('line\tword\tsigns\tfrozen_key\twith_rules\tclass\n'+'\n'.join('\t'.join(o) for o in out)+'\n')
print('signs used',i,'of',len(T),'words',N,dict(c)); print('strict (S+C) %d/%d = %.3f ; with the sign rules (S+C+R) %d/%d = %.3f'%(c['S']+c['C'],N,(c['S']+c['C'])/N,c['S']+c['C']+c['R'],N,(c['S']+c['C']+c['R'])/N))
