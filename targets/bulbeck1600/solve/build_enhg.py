import csv, glob, re, unicodedata, sys, os, numpy as np
csv.field_size_limit(10**9)
base=os.environ.get('DTA_DIR', 'corpora/german/DTA')  # DTA CSVs from github.com/alexanderboxer/voynich-attack
dirs=sorted(d for d in os.listdir(base) if d[:4].isdigit() and 1520<=int(d[:4])<=1660)
A='abcdefghiklmnopqrstuvwxyz_'   # j->i ; u,v,w kept apart ; _ = word gap
def norm(t):
    t=t.lower().replace('ſ','s').replace('ꝛ','r').replace('ß','ss').replace('æ','ae').replace('œ','oe')
    t=unicodedata.normalize('NFKD',t)
    t=''.join(ch for ch in t if not unicodedata.combining(ch))
    t=t.replace('j','i')
    t=re.sub('[^a-z]+',' ',t)
    return t
out=[]; tot=0; used=[]
for d in dirs:
    fs=glob.glob(f'{base}/{d}/*.csv')
    if not fs: continue
    try:
        rows=list(csv.DictReader(open(fs[0],encoding='utf-8',errors='ignore')))
    except Exception as e:
        print('skip',d,e); continue
    s=' '.join(r.get('textstring_rich') or '' for r in rows)
    s=norm(s)
    out.append(s); tot+=len(s); used.append((d,len(s)))
# legacy recipe/alchemy texts (orig spelling)
txt=' '.join(out)
txt=re.sub(' +',' ',txt)
print(len(used),'texts',len(txt),'chars')
open('enhg_used.txt','w').write('\n'.join(f'{d}\t{n}' for d,n in used))
open('enhg_sample.txt','w').write(txt[:3_000_000])
ix=np.full(256,-1,np.int64)
for i,c in enumerate(A): ix[ord(c if c!='_' else ' ')]=i
x=ix[np.frombuffer(txt.encode('ascii','ignore'),np.uint8)]; x=x[x>=0]
K=len(A); P=np.tile(1.0/K,K)
O=int(sys.argv[1]) if len(sys.argv)>1 else 5
for o in range(1,O+1):
    code=np.zeros(len(x)-o+1,np.int64)
    for j in range(o): code=code*K+x[j:len(x)-o+1+j]
    c=np.bincount(code,minlength=K**o).astype(np.float64).reshape(-1,K)
    tot=c.sum(1,keepdims=True); types=(c>0).sum(1,keepdims=True)+1.0
    back=np.tile(P.reshape(-1,K),(c.shape[0]//P.reshape(-1,K).shape[0],1)) if o>1 else P.reshape(1,K)
    P=((c+types*back)/(tot+types)).reshape(-1)
fn=f'enhg_{O}.bin'
with open(fn,'wb') as f: np.array([K,O],np.int32).tofile(f); np.log(P).astype(np.float32).tofile(f)
uni=np.bincount(x,minlength=K)/len(x)
print(' '.join(f'{A[i]}:{uni[i]*100:.1f}' for i in np.argsort(-uni)))
print('wrote',fn)
