"""Ranks the phrase matches by the text round them. usage: rank_cribs.py cribs.tsv vocab_dir out.tsv
The line of the match and the next one are deciphered with the key that matched; gain = mean letter-triple score after less before, and share of letters in words of 50+ books after and before. Calendar and letter-list lines are left out.
Real keys and wrong keys go through the same steps."""
import sys,re,collections,numpy as np,core,cribs as C
lp=np.load(sys.argv[2]+'/lp.npy');DF=np.load(sys.argv[2]+'/df.npy',mmap_mode='r');K={}
for kn,real,k in C.KEYS:
    # k: plain -> cipher, for letters as strings or codes
    inv=np.arange(26,dtype=np.uint8);f=lambda c:k.get(c,c) if isinstance(k,dict) else k[core.IX[c]]
    for c in sorted(core.A,key=lambda c:f(c)!=c if isinstance(f(c),str) else 1):
        z=f(c);z=core.IX[z] if isinstance(z,str) else int(z);inv[z]=core.IX[c]
    K[kn]=inv
def sc(x):
    z=x.astype(int);z=np.r_[0,z,0];z=z[~((z==0)&(np.r_[1,z[:-1]]==0))];return lp[(z[:-2]*25+z[1:-1])*25+z[2:]].mean() if len(z)>3 else -9
def cov(t,x):
    a=h=0
    for m in re.finditer(r'\S+',t):
        i,j=m.span()
        if 3<=j-i<=24:a+=j-i;h+=(j-i)*(core.wdf(x,i,j,DF)>=(50 if j-i>3 else 2000))
    return h/max(a,1)
R=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf8')];O=[];S=set()
for r in R:
    t=' '.join(w for w in r[12].split());x=core.enc(t);x=np.where(x>24,0,x).astype(np.uint8);n=int(((x>0)&(x<24)).sum())
    if n<12 or len(re.findall(r'\bkl|\bkł|(?:^| )\.?\w\.',t.lower()))>=2 or (r[7],r[11],r[2]) in S:continue
    S.add((r[7],r[11],r[2]));y=K[r[2]][x];s=''.join(core.A[v-1] if 0<v<24 else ' ' if v==0 else '~' for v in y);tt=''.join(' ' if v==0 else 'a' for v in x)
    g=sc(y)-sc(x);a,b=cov(tt,y),cov(tt,x);O.append((round(g+2*(a-b),2),r[1],r[2],r[3],r[0],round(g,2),round(a,2),round(b,2),*r[7:12],s[:140],r[12][:140]))
O.sort(key=lambda r:-r[0]);open(sys.argv[3],'w',encoding='utf8',newline='\n').writelines('\t'.join(map(str,r))+'\n' for r in O)
print(len(O),{t:{k:sum(1 for r in O if r[0]>=t and r[1]==k) for k in('real','ctl')} for t in(0,.5,1,1.5,2)})
