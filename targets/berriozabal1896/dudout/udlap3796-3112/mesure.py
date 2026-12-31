"""Single measurement. usage: python3 -I -B mesure.py key.tsv groups.txt clear.txt
groups.txt: sheet lines; clear words in [ ]; groups separated by spaces, ? = doubtful, ?? = illegible. clear.txt: the clear of the cipher part."""
import json,random,re,sys,unicodedata
HELD=20; SEED=19101004; N=200
def norm(s):
    s=s.lower().replace('ñ','\1')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).replace('\1','ñ')
    return re.sub('[^a-zñ]','',s)
def key(p):
    K={}
    for l in open(p,encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if len(c)>1 and c[0].isdigit(): K[c[0]]=c[1]
    return K
def groups(p):
    t=' '.join(l for l in open(p,encoding='utf-8') if not l.startswith('#'))
    return [g if g=='??' else g.rstrip('?') for g in re.sub(r'\[[^\]]*\]',' ',t).split()]
def align(C,P,K):
    n,m=len(C),len(P)
    F=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1):
            if i==0 or j==0: F[i][j]=-(i+j); continue
            F[i][j]=max(F[i-1][j-1]+(K.get(C[i-1])==P[j-1]),F[i-1][j]-1,F[i][j-1]-1)
    i,j=n,m; A=[None]*n
    while i or j:
        if i and j and F[i][j]==F[i-1][j-1]+(K.get(C[i-1])==P[j-1]): A[i-1]=j-1; i-=1; j-=1
        elif i and F[i][j]==F[i-1][j]-1: i-=1
        else: j-=1
    return A
def score(C,P,K,a=0):
    A=align(C,P,K)
    v=[i for i in range(a,len(C)) if C[i] in K]
    ok=sum(A[i] is not None and P[A[i]]==K[C[i]] for i in v)
    return ok,len(v),len(C)-a
def main():
    K=key(sys.argv[1]); C=groups(sys.argv[2]); P=norm(open(sys.argv[3],encoding='utf-8').read())
    r=random.Random(SEED); ks=list(K); W=[]
    for _ in range(N):
        v=list(K.values()); r.shuffle(v); W.append(dict(zip(ks,v)))
    out={'groups':len(C),'clear_letters':len(P)}
    for name,a in (('decisive_from_21',HELD),('whole',0)):
        ok,v,n=score(C,P,K,a); w=[score(C,P,k,a) for k in W]
        b=max(x[0]/x[1] for x in w)
        out[name]={'equal':ok,'valued':v,'all':n,'S':round(ok/v,4),'S_all_groups':round(ok/n,4),'best_of_200':round(b,4),
                   'mean_of_200':round(sum(x[0]/x[1] for x in w)/N,4)}
    d=out['decisive_from_21']; out['reached']=d['S']>=.85 and d['S']>=d['best_of_200']+.30
    print(json.dumps(out,indent=1))
if __name__=='__main__': main()
