# EM d'alignement monotone jeton -> fragment de clair (0..L lettres), avec lettres de clair non émises (pénalité)
import sys,re,unicodedata,math,collections,json
import os
L=int(os.environ.get('LMAX','5'))
W=int(__import__('os').environ.get('BAND','350'))
def band(i,n,m):
    c=int(i*m/max(n,1)); return max(0,c-W),min(m,c+W)
LP=([0.01,0.45,0.4,0.12,0.02,0.002]+[0.0015]*20)[:L+1]
def norm_clear(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=s.replace('ç','z')
    s=re.sub(r'[^a-zñ]','',s)
    s=s.replace('v','u').replace('j','i').replace('y','i').replace('ñ','n').replace('h','')
    return s
def load_cipher(f):
    toks=[]
    for line in open(f,encoding='utf-8'):
        if line.startswith('#'): continue
        line=re.sub(r'//.*?//','',line)
        for t in line.split():
            t=t.rstrip('|-:=').strip()
            if t: toks.append(t)
    return toks
def load_pairs(spec):
    P=[]
    for c,p in spec:
        toks=load_cipher(c); clear=norm_clear(open(p,encoding='utf-8').read())
        P.append((toks,clear))
    return P
def em(P,iters=25,ins=1e-3,init=None):
    # init
    prob=collections.defaultdict(lambda:1e-4)
    lenprior=[0.05,0.35,0.35,0.15,0.07,0.03]
    def p(t,ch):
        return prob.get((t,ch),None)
    tab=dict(init) if init else {}
    for it in range(iters):
        cnt=collections.defaultdict(float); tot=collections.defaultdict(float); LL=0
        for toks,cl in P:
            n,m=len(toks),len(cl)
            def e(i,j,k):
                ch=cl[j:j+k]
                if it==0 and not init: return LP[k]
                v=tab.get((toks[i],ch))
                return (v if v else 1e-4)*LP[k]
            # forward with scaling via log
            F=[[-1e300]*(m+1) for _ in range(n+1)]; F[0][0]=0.0
            def lse(a,b):
                if a<b: a,b=b,a
                if b<-1e299: return a
                return a+math.log1p(math.exp(b-a))
            lins=math.log(ins)
            for i in range(n+1):
                Fi=F[i]
                lo,hi=band(i,n,m)
                for j in range(lo,hi+1):
                    v=Fi[j]
                    if v<-1e299: continue
                    if j<m: Fi[j+1]=lse(Fi[j+1],v+lins)   # lettre de clair non émise
                    if i<n:
                        Fn=F[i+1]
                        for k in range(0,L+1):
                            if j+k>m: break
                            Fn[j+k]=lse(Fn[j+k],v+math.log(e(i,j,k)))
            B=[[-1e300]*(m+1) for _ in range(n+1)]; B[n][m]=0.0
            for i in range(n,-1,-1):
                Bi=B[i]
                lo,hi=band(i,n,m)
                for j in range(hi,lo-1,-1):
                    v=-1e300
                    if j<m: v=lse(v,Bi[j+1]+lins)
                    if i<n:
                        Bn=B[i+1]
                        for k in range(0,L+1):
                            if j+k>m: break
                            v=lse(v,Bn[j+k]+math.log(e(i,j,k)))
                    if i==n and j==m: v=0.0
                    Bi[j]=v
            Z=F[n][m]; LL+=Z
            for i in range(n):
                lo,hi=band(i,n,m)
                for j in range(lo,hi+1):
                    if F[i][j]<-1e299: continue
                    for k in range(0,L+1):
                        if j+k>m: break
                        lp=F[i][j]+math.log(e(i,j,k))+B[i+1][j+k]-Z
                        if lp>-12:
                            w=math.exp(lp); cnt[(toks[i],cl[j:j+k])]+=w; tot[toks[i]]+=w
        tab={k:v/tot[k[0]] for k,v in cnt.items()}
        print('iter',it,'LL',round(LL,1),file=sys.stderr)
    return tab
def viterbi(toks,cl,tab,ins=1e-3):
    n,m=len(toks),len(cl); lins=math.log(ins)
    V=[[(-1e300,None)]*(m+1) for _ in range(n+1)]; V[0][0]=(0.0,None)
    lp=[0.05,0.35,0.35,0.15,0.07,0.03]
    for i in range(n+1):
        lo,hi=band(i,n,m)
        for j in range(lo,hi+1):
            v=V[i][j][0]
            if v<-1e299: continue
            if j<m and v+lins>V[i][j+1][0]: V[i][j+1]=(v+lins,(i,j,'ins'))
            if i<n:
                for k in range(0,L+1):
                    if j+k>m: break
                    pr=(tab.get((toks[i],cl[j:j+k])) or 1e-4)*LP[k]
                    s=v+math.log(pr)
                    if s>V[i+1][j+k][0]: V[i+1][j+k]=(s,(i,j,k))
    out=[]; i,j=n,m
    while (i,j)!=(0,0):
        bp=V[i][j][1]
        if bp[2]=='ins': out.append(('·',cl[bp[1]])); i,j=bp[0],bp[1]
        else: out.append((toks[bp[0]],cl[bp[1]:bp[1]+bp[2]])); i,j=bp[0],bp[1]
    return out[::-1]
if __name__=='__main__':
    T='working/transcr/'
    spec=[(T+a,T+b) for a,b in json.loads(sys.argv[1])]
    P=load_pairs(spec)
    init=None
    if len(sys.argv)>4:
        J=json.load(open(sys.argv[4])); init={tuple(k.split('\t')):v for k,v in J.items()}
    tab=em(P,int(sys.argv[2]) if len(sys.argv)>2 else 20,init=init)
    json.dump({f'{a}\t{b}':v for (a,b),v in tab.items() if v>0.02},open(sys.argv[3],'w'),ensure_ascii=False,indent=0)
    for (toks,cl),(c,_) in zip(P,spec):
        al=viterbi(toks,cl,tab)
        print('##',c); print(' '.join(f'{t}={ch or "∅"}' for t,ch in al))
