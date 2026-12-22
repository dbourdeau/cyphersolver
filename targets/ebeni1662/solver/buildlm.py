# Builds the character 4-gram table (interpolated) and word list from the 16th-17th c. letters of MEK 06208, without no. 211 (Ebeni).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import common,numpy as np,glob,re,html,random,json
R=sys.argv[1] if len(sys.argv)>1 else 'mek06208'  # folder with the unpacked https://mek.oszk.hu/06200/06208/06208html.zip
def docs():
    out=[]
    for f in sorted(glob.glob(R+'/**/*.htm*',recursive=True)):
        b=open(f,'rb').read(); t=None
        for e in ('utf8','latin2'):
            try: t=b.decode(e); break
            except: pass
        t=re.sub(r'(?s)<head.*?</head>|<(script|style).*?</\1>','',t); t=html.unescape(re.sub(r'<[^>]+>',' ',t))
        if 'Ebeni István Teleki' in t[:3000] and 'index' not in f: print('skip',f); continue
        t=re.sub(r'\[[^\]]*\]','',t); out.append((os.path.basename(f),common.fold(t).strip()))
    return out
if __name__=='__main__':
    D=docs(); print(len(D),sum(len(t) for _,t in D)); random.seed(1); idx=list(range(len(D))); random.shuffle(idx); hold=set(idx[:len(D)//8])
    tr=' '.join(t for i,(n,t) in enumerate(D) if i not in hold); pl=' '.join(t for i,(n,t) in enumerate(D) if i in hold)
    A=common.AL+' '; N=len(A); ix={c:i for i,c in enumerate(A)}
    x=np.array([ix[c] for c in tr]); 
    n1=np.bincount(x,minlength=N)+1.; p=n1/n1.sum()
    for k in (2,3,4):
        code=np.zeros(len(x)-k+1,int)
        for j in range(k): code=code*N+x[j:len(x)-k+1+j]
        c=np.bincount(code,minlength=N**k).astype(float).reshape(-1,N); lam=5.; p=(c+lam*np.tile(p.reshape(-1,N),(N**k//p.size if p.size>=N else 1,1))[:c.shape[0]]*1.)/(c.sum(1,keepdims=True)+lam); p=p.ravel()
    lm=np.log(p).astype('f4')
    W=os.path.join(common.BASE,'work'); open(W+'/lm.bin','wb').write(np.int32(N).tobytes()+lm.tobytes()); open(W+'/plain_hold.txt','w').write(pl); open(W+'/train.txt','w').write(tr); print(N,lm.shape)
