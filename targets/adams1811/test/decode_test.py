"""adams1811: the frozen decode test of 5 Dec 2026 (pass marks fixed before any table was applied: coverage >= 0.60,
agreement >= 0.80, and the real agreement above the best of 200 shuffled tables by >= 0.40).
Inputs: transcription/MERGED_FROZEN.txt (frozen), test/plain_passages.txt (Russell's decipherment as read before decoding),
targets/armstrong/key972.js or targets/jqa/code_table.tsv. Usage: python targets/adams1811/test/decode_test.py 972 200
(or 1385 50). Writes test/aligned_<table>.tsv. Same code as the run of 5 Dec 2026; only the file paths are changed.
"""
import json,re,random,sys
from pathlib import Path
T=Path(__file__).resolve().parent.parent  # targets/adams1811
R=T.parent  # targets/
random.seed(1811)
D='.'
def load_trans(p):
    passages=[];cur=None
    for l in open(p,encoding='utf-8'):
        l=l.strip()
        if l.startswith('# page'):
            cur=[];passages.append((l[2:],cur));continue
        if l.startswith('#') or not l: continue
        for t in l.split():
            if t in('{u','u}','=','-','|'): continue
            cur.append(t)
    return passages
def norm(t):
    if t.startswith('['): return ('W',t.strip('[]').lower())
    t=t.split('/')[0]
    n=re.match(r'(\d+)',t).group(1)
    return ('N',str(int(n)))
def k972():
    s=open(R/'armstrong'/'key972.js',encoding='utf-8-sig').read()
    K=json.loads(re.search(r'const KEY = (\{.*?\});',s,re.S).group(1))
    return {k:v[0] for k,v in K.items()}
def k1385():
    K={}
    for l in open(R/'jqa'/'code_table.tsv',encoding='utf-8'):
        if l.startswith('#'): continue
        f=l.rstrip('\n').split('\t')
        if len(f)>=2: K[f[0]]=f[1]
    return K
def letters(s): return re.sub(r'[^a-z]','',s.lower())
def align(toks,plain,K):
    # toks: list of ('N',num) or ('W',word); plain letters string
    n=len(toks);L=len(plain);INF=1e9
    dp=[[INF]*(L+1) for _ in range(n+1)];bk=[[None]*(L+1) for _ in range(n+1)]
    dp[0][0]=0
    for i in range(n):
        kind,v=toks[i]
        r=letters(K.get(v,'')) if kind=='N' else letters(v)
        keyed = kind=='W' or (r!='')
        row=dp[i];nrow=dp[i+1];brow=bk[i+1]
        for j in range(L+1):
            c=row[j]
            if c>=INF: continue
            if keyed:
                m=len(r)
                if plain.startswith(r,j):
                    if c<nrow[j+m]: nrow[j+m]=c;brow[j+m]=(j,1)
                for m2 in range(1,15):
                    if j+m2>L: break
                    if c+1<nrow[j+m2]: nrow[j+m2]=c+1;brow[j+m2]=(j,0)
            else:
                for m2 in range(1,15):
                    if j+m2>L: break
                    if c+0.3<nrow[j+m2]: nrow[j+m2]=c+0.3;brow[j+m2]=(j,2)
    # backtrack
    j=L;out=[]
    for i in range(n,0,-1):
        pj,f=bk[i][j];out.append((toks[i-1],plain[pj:j],f));j=pj
    return out[::-1]
def score(passages,plains,K):
    hit=keyed=0;res=[]
    for (name,toks),pl in zip(passages,plains):
        T=[norm(t) for t in toks]
        a=align(T,letters(pl),K)
        for (kind,v),seg,f in a:
            if kind=='N' and v in K and letters(K[v]):
                keyed+=1;hit+= f==1
        res.append((name,a))
    return hit,keyed,res
if __name__=='__main__':
    which=sys.argv[1]
    K=k972() if which=='972' else k1385()
    P=load_trans(T/'transcription'/'MERGED_FROZEN.txt')
    # p01 block1 = P1, p01 block2 = P2, p02 = P3, p05 = P4
    plains=[l.split('|',1)[1] for l in open(T/'test'/'plain_passages.txt',encoding='utf-8')]
    allnums=[norm(t)[1] for _,ts in P for t in ts if not t.startswith('[')]
    cov=sum(1 for x in allnums if x in K)
    print(which,'tokens',len(allnums),'in table',cov,round(cov/len(allnums),3))
    hit,keyed,res=score(P,plains,K)
    print('agreement',hit,keyed,round(hit/keyed,3))
    if len(sys.argv)>2:
        nsh=int(sys.argv[2]);best=0;vals=list(K.values());keys=list(K.keys());sc=[]
        for s in range(nsh):
            random.shuffle(vals);KS=dict(zip(keys,vals))
            h,k,_=score(P,plains,KS);sc.append(h/k if k else 0)
        print('shuffles',nsh,'best',round(max(sc),3),'mean',round(sum(sc)/len(sc),3))
    with open(T/'test'/f'aligned_{which}.tsv','w',encoding='utf-8',newline='\n') as f:
        f.write('passage\ttoken\ttable_reading\tdecipherment_letters\tstatus\n')
        for name,a in res:
            for (kind,v),seg,fl in a:
                st={1:'MATCH',0:'MISMATCH',2:'not in table'}[fl] if kind=='N' else ('clear word' if fl==1 else 'clear word misaligned')
                f.write(f'{name}\t{v}\t{K.get(v,"") if kind=="N" else v}\t{seg}\t{st}\n')
