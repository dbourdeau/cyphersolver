"""After the measure: apply the f. 7r key to transcriptions A and B (made on 28 Dec without a key), f. 7v. Labels are folded as below."""
import re,sys,random
from key import pairs,key,measure,lines,norm,edits
FOLD={'/':'SL','c':'C','I':'i','7p':'7P','m?':'ME','Sao':'SED','z2':'2','LL':'L','LL?':'L','FRA':'FRA','q':'q','g':'gb','H8':'INF'}
k={s:v[0] for s,v in key(pairs()[0]).items()}; G=dict(lines('data/gloss_7v.txt'))
mine={l:[s for p in b.split('|') for s in (p.split('=',1)[1] if '=' in p else p).split()] for f in ('data/signs_gloss_7r.txt','data/signs_7v.txt') for l,b in lines(f)}
F2={'g':'gb','8':'5','E':'e','q̶':'q','T':'L','PSI':'PHI'}   # distinctions A and B do not make throughout
def nw(a,b):
    D=[[i+j if i*j==0 else 0 for j in range(len(b)+1)] for i in range(len(a)+1)]
    for i in range(1,len(a)+1):
        for j in range(1,len(b)+1): D[i][j]=min(D[i-1][j-1]+(a[i-1]!=b[j-1]),D[i-1][j]+1,D[i][j-1]+1)
    return D[-1][-1]
for x in 'AB':
    T={}
    for l in open(sys.argv[1]+f'/transcription_{x}.md',encoding='utf8'):
        m=re.match(r'\s*(L7[rv]\.\d+) signs: *(.*)',l)
        if m: T[m.group(1)]=[FOLD.get(s,FOLD.get(s.rstrip('?'),s.rstrip('?'))) for s in m.group(2).split()]
    for pg in ('L7r','L7v'):
        e=t=0
        for l in T:
            if l.startswith(pg):
                a=[F2.get(s,s) for s in T[l]]; b=[F2.get(s,s) for s in mine[l]]; e+=nw(a,b); t+=max(len(a),len(b))
        print(x,pg,'same signs as ours',round(1-e/t,3),t)
    def me(k):
        E=N=0
        for l in G:
            if G[l]=='none': continue
            d=''.join(k.get(s,'?') for s in T[l]); g=norm(G[l].replace(' ','')); e,n=edits(d,g); E+=e; N+=max(n,len(g.replace('#','')))
        return 1-E/N
    r=random.Random(20261231); ss=sorted(k); W=[]
    for _ in range(200):
        v=[k[s] for s in ss]; r.shuffle(v); W.append(me(dict(zip(ss,v))))
    print(x,'f. 7v signs read with the key:',round(me(k),3),'best control',round(max(W),3))
