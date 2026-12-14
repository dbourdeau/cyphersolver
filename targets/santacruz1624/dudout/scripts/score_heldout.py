import sys,random
sys.path.insert(0,sys.argv[4])
from em_align import load_cipher,norm_clear
from decode import load_key,decode
from score_words import words,lcs_match
K=load_key(sys.argv[1]); toks=load_cipher(sys.argv[2]); W=words(open(sys.argv[3]).read()); clear=''.join(W)
def sc(K):
    d=norm_clear(''.join(decode(toks,K,mark=False))); mb=lcs_match(d,clear); k=0; ok=0
    for w in W:
        if all(mb[k:k+len(w)]): ok+=1
        k+=len(w)
    return ok/len(W), sum(mb)/len(clear)
w,c=sc(K); print('S_mots',round(w,3),'car',round(c,3),'n_mots',len(W),'n_car',len(clear))
random.seed(1); vals=list(K.values()); keys=list(K.keys()); nw=[];nc=[]
for i in range(200):
    v=vals[:]; random.shuffle(v); a,b=sc(dict(zip(keys,v))); nw.append(a); nc.append(b)
nw.sort(); nc.sort(); print('temoins mots med',round(nw[100],3),'p99',round(nw[197],3),'max',round(nw[-1],3),'| car med',round(nc[100],3),'max',round(nc[-1],3))
print('PASS' if (w>=0.85 and w>=nw[-1]+0.30) else 'FAIL')
