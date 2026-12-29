import re,unicodedata,random,numpy as np
from rapidfuzz import fuzz
from frags import F
R={'ꝑ':'per','ꝓ':'pro','\uf1ac':'ue','ꝯ':'co','⁊':'et','&':'et','ꝰ':'us','ꝵ':'ru','ꝗ':'qui','ꝙ':'quod','Ꝙ':'quod','ł':'l','ħ':'h','ẜ':'ser','đ':'d','᷑':'ur','ꝭ':'is','÷':'est','ꝟ':'uer'}
D={}
def ch(c):
    if c in R:return R[c]
    o=''.join(x for x in unicodedata.normalize('NFKD',c).lower() if 'a'<=x<='z')
    return o.translate(str.maketrans({'v':'u','j':'i','y':'i','k':'c','h':None,'m':None,'n':None}))
class T(dict):
    def __missing__(s,k):
        s[k]=v=ch(chr(k));return v
TT=T()
for a,b in {0x363:'a',0x364:'e',0x365:'i',0x366:'o',0x367:'u',0x368:'c',0x369:'d',0x36c:'r',0x36d:'t'}.items():TT[a]=b
def norm(t):
    t=t.translate(TT).replace('ae','e').replace('oe','e').replace('ph','f')
    return re.sub(r'(.)\1+',r'\1',t)
K=5;B=26**np.arange(K)[::-1]
def codes(s):
    a=np.frombuffer(s.encode(),np.uint8).astype(np.int64)-97
    n=len(a)-K+1
    if n<1:return np.zeros(0,np.int64)
    c=np.zeros(n,np.int64)
    for i in range(K):c=c*26+a[i:i+n]
    return c
random.seed(1)
frs=[(i,w,c,norm(t)) for i,w,c,t in F]
# null fragments: same words, shuffled order
for i,w,c,t in F:
    if i[:2]!='C_':
        x=t.split();random.shuffle(x);frs.append(('N_'+i,'NULL',c,norm(''.join(x))))
kc=[];kf=[];ko=[]
for j,f in enumerate(frs):
    c=codes(f[3]);kc.append(c);kf.append(np.full(len(c),j,dtype=np.int64));ko.append(np.arange(len(c),dtype=np.int64))
kc,kf,ko=map(np.concatenate,(kc,kf,ko))
o=np.argsort(kc,kind='stable');kc,kf,ko=kc[o],kf[o],ko[o]
bm=np.zeros(26**K,bool);bm[kc]=1
def scan(text,seeds=6,thr=68):
    s=norm(text);c=codes(s);p=np.nonzero(bm[c])[0] if len(c) else []
    if len(p)==0:return s,[]
    a=np.searchsorted(kc,c[p]);b=np.searchsorted(kc,c[p],'right');n=b-a
    P=np.repeat(p,n).astype(np.int64);ix=np.repeat(a-np.concatenate(([0],np.cumsum(n)[:-1])),n)+np.arange(n.sum())
    f=kf[ix];d=P-ko[ix]+5000;W=24;out={}
    for sh in(0,W//2):
        k=f*(10**9)+(d+sh)//W
        u,ct=np.unique(k,return_counts=True)
        for x in u[ct>=seeds]:
            j=int(x//10**9);q=max(0,int(x%10**9)*W-sh-5000);t=frs[j][3]
            w=s[max(0,q-20):q+len(t)+44];r=fuzz.partial_ratio(t,w)
            if r>=thr:
                kk=(j,q//150)
                if r>out.get(kk,(0,))[0]:out[kk]=(r,q)
    return s,[(frs[j][0],frs[j][1],frs[j][2],round(r,1),q,s[max(0,q-120):q+len(frs[j][3])+120]) for (j,_),(r,q) in out.items()]
