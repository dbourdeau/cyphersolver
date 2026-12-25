"""Does the inv. 270 key (Van der Tocht, 1676), as already published, read the 1677 letter? One run."""
import json,re,random,csv,io,sys
def rd(p): return open(p,encoding='utf-8').read()
def norm(s):
    s=s.lower().replace('ij','y'); s=re.sub(r'[^a-z?]','',s)
    return s.replace('v','u').replace('j','i').replace('ck','k')
key={}
for c,v in json.loads(rd('key_K1.json'))['key'].items(): key[c]=v['primary']
for r in csv.DictReader(io.StringIO(rd('key_7274.tsv')),delimiter='\t'):
    if r['status'] in('K','P'): key[r['group']]=re.split(r'[ /]',r['value'])[0]
for l in rd('key_K2_v4.tsv').splitlines():
    f=l.split('\t')
    if l.startswith('#') or len(f)<6 or f[5]!='sûr' or '0' in f[0]: continue
    key.setdefault(f[0],re.split(r'[ /(]',f[1])[0])
TITLE={'133','CC','BB','X'}
C={l.split()[0]:[g for g in l.split()[1:] if g!='|'] for l in rd('cipher_frozen.txt').splitlines() if l and l[0]=='P'}
T={l.split()[0]:norm(re.sub(r'<.>','',l.split(None,1)[1])) for l in rd('clear_frozen.txt').splitlines() if l and l[0]=='P'}
def dec(k): return {p:''.join(norm(k.get(g,'?')) or '?' for g in gs if g not in TITLE and not(p=='P3' and g=='336')) for p,gs in C.items()}
def lev(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        e=[i]
        for j,y in enumerate(b,1): e.append(min(d[j]+1,e[-1]+1,d[j-1]+(x!=y)))
        d=e
    return d[-1]
def score(k):
    D=dec(k); return 1-sum(lev(D[p],T[p]) for p in T)/sum(max(len(D[p]),len(T[p])) for p in T)
if __name__=='__main__':
    s=score(key); random.seed(20261225)
    A=[c for c in key if not(c.isdigit() and len(c)==3)]; W=[c for c in key if c.isdigit() and len(c)==3]
    w=[]
    for _ in range(1000):
        k={}
        for cl in(A,W):
            v=[key[c] for c in cl]; random.shuffle(v); k.update(zip(cl,v))
        w.append(score(k))
    w.sort(); allg=[g for p in C for g in C[p] if g not in TITLE]
    print('groups',len(allg)+sum(g in TITLE for p in C for g in C[p]),'with value',sum(g in key for g in allg),'of',len(allg))
    print('missing',sorted({g for g in allg if g not in key},key=int))
    print('score %.4f'%s,'controls median %.4f p99 %.4f max %.4f'%(w[500],w[989],w[-1]))
    print('criterion', s>=.85 and s>=w[-1]+.30)
    for p in T: print(p,'\n  dec',dec(key)[p],'\n  ref',T[p])
