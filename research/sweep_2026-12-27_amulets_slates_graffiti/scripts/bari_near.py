"""Longest run of the plate with at most 2 misses in the word initials of a corpus (F=S), 10 reading orders, words with and without 'et'; shuffled plates and
planted passages as controls. usage: bari_near.py files/zip. Seeds: any run of 12 or more with 2 misses holds an exact 4-letter block."""
import sys,random,re,zipfile,unicodedata
import numpy as np
src=open(sys.path[0]+'/bari_match.py',encoding='utf-8').read(); ns={}
i=src.index('def orders'); j=src.index('\ndef ',i+5) if '\ndef ' in src[i+5:] else None
exec(src[i:j],ns); orders=ns['orders']; random.seed(4)
S={};R={}
for l in open(sys.path[0]+'/bari.txt',encoding='utf-8'):
    k,*v=l.replace('F','S').split(); S[k]=''.join(v); R[k]=v
raw=[]
for a in sys.argv[1:]:
    if a.endswith('.zip'):
        z=zipfile.ZipFile(a); raw+=[z.read(f).decode('utf-8','replace') for f in z.namelist() if f.endswith('.txt')]
    else: raw.append(open(a,encoding='utf-8',errors='replace').read())
t=re.sub(r'[-¬]\s*\n\s*','','\n'.join(raw)); t=unicodedata.normalize('NFD',t.lower()); t=re.sub('[\u0300-\u036f]','',t).replace('j','i').replace('u','v'); W=re.findall('[a-z]+',t); del raw,t
E=lambda s:np.frombuffer(s.encode(),np.uint8)
def code(a): x=a.astype(np.int64)-65; return ((x[:-3]*26+x[1:-2])*26+x[2:-1])*26+x[3:]
def best(q,C,order,srt):
    a=E(q); cq=code(a); lo=np.searchsorted(srt,cq,'left'); hi=np.searchsorted(srt,cq,'right'); n=hi-lo
    p=np.repeat(np.arange(len(cq)),n); k=order[np.concatenate([np.arange(x,y) for x,y in zip(lo,hi)])] if n.sum() else np.array([],int)
    ends=[]
    for d in (1,-1):                      # letters matched after 0,1,2 misses each way
        r=np.zeros((3,len(p)),int); miss=np.zeros(len(p),int); alive=np.arange(len(p)); step=0; pp=p+3 if d>0 else p.copy(); kk=k+3 if d>0 else k.copy()
        r[:]=0
        while len(alive) and step<700:
            step+=1; x=pp[alive]+d*step; y=kk[alive]+d*step; ok=(x>=0)&(x<len(a))&(y>=0)&(y<len(C)); alive=alive[ok]; x=x[ok]; y=y[ok]
            m=a[x]!=C[y]; miss[alive[m]]+=1; alive=alive[miss[alive]<3]
            for v in range(3): w=alive[miss[alive]<=v]; r[v,w]=step
        ends.append(r)
    f,b=ends; tot=np.max([f[v]+b[2-v] for v in range(3)],axis=0)+4; g=int(tot.argmax()); return int(tot[g]),int(p[g]),int(k[g])
sh=lambda:{k:''.join(random.sample(v,len(v))) for k,v in S.items()}
def allo(s): return orders(s,{k:[s[k][i:i+4] for i in range(0,72,4)] for k in ('left','right')})
for name,drop in (('all words',set()),('without et',{'et'})):
    w=[x for x in W if x not in drop]; s=''.join(x[0] for x in w).upper().replace('F','S'); C=E(s); c=code(C); o=np.argsort(c,kind='stable'); srt=c[o]
    r=sorted(((*best(q,C,o,srt),k) for k,q in allo(S).items()),reverse=True); L,p,k,n=r[0]
    print('==',name,len(w),'words; plate longest with 2 misses:',L,'|',n,'|',' '.join(w[max(0,k-8):k+12]),flush=True)
    print('   shuffled',sorted((max(best(q,C,o,srt)[0] for q in allo(sh()).values()) for _ in range(8)),reverse=True),flush=True)
    pl=[]
    for _ in range(6):
        i=random.randrange(len(s)-700); pl.append(best(''.join(random.choice('ACDEIMPQSTV') if random.random()<.05 else x for x in s[i:i+624]),C,o,srt)[0])
    print('   planted, 5% wrong',pl,flush=True)
