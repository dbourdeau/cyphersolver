# Score MOTS : proportion des mots du clair d'époque dont toutes les lettres sont retrouvées (alignement LCS) ; + témoins permutés
import sys,random,re,unicodedata
sys.path.insert(0,__file__.rsplit('/',1)[0])
from em_align import load_cipher,norm_clear
from decode import load_key,decode
def words(s):
    return [norm_clear(w) for w in s.split() if norm_clear(w)]
def lcs_match(a,b):
    n,m=len(a),len(b); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n-1,-1,-1):
        for j in range(m-1,-1,-1):
            D[i][j]=D[i+1][j+1]+1 if a[i]==b[j] else max(D[i+1][j],D[i][j+1])
    i=j=0; mb=[False]*m
    while i<n and j<m:
        if a[i]==b[j]: mb[j]=True; i+=1; j+=1
        elif D[i+1][j]>=D[i][j+1]: i+=1
        else: j+=1
    return mb
if __name__=='__main__':
    K=load_key(sys.argv[1]); toks=load_cipher(sys.argv[2]); W=words(open(sys.argv[3]).read()); clear=''.join(W)
    def sc(K):
        d=norm_clear(''.join(decode(toks,K,mark=False))); mb=lcs_match(d,clear)
        k=0; ok=0
        for w in W:
            if all(mb[k:k+len(w)]): ok+=1
            k+=len(w)
        return ok/len(W), sum(mb)/len(clear)
    w,c=sc(K); print('mots',round(w,3),'caracteres',round(c,3),'n_mots',len(W))
    random.seed(1); vals=list(K.values()); keys=list(K.keys()); nw=[];nc=[]
    for i in range(200):
        v=vals[:]; random.shuffle(v); a,b=sc(dict(zip(keys,v))); nw.append(a); nc.append(b)
    nw.sort(); nc.sort(); print('temoins mots med',round(nw[100],3),"p99",round(nw[197],3),'| car med',round(nc[100],3),"p99",round(nc[197],3))
    