# Disk model: 01-26, 27-52, 53-78, 79-00, each a run of the 26-letter alphabet (4 offsets). Ciphertext-only search.
import sys,gzip,json,random,math
from collections import Counter
D=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/';ROOT=D+'../../../'
AZ='abcdefghijklmnopqrstuvwxyz'
es=json.load(gzip.open(ROOT+'lang/lexicons/es.json.gz'));es={w:c for w,c in es.items() if w.isascii() and w.isalpha() and c>=5}
rnd=random.Random(481575)
ws,cs=zip(*es.items());txt=''.join(rnd.choices(ws,cs,k=150000))
Q=Counter(txt[i:i+4] for i in range(len(txt)-3));T=len(txt);LQ={k:math.log(v/T) for k,v in Q.items()};FL=math.log(.1/T)
def load(fn,pages=None):
    S=[[]]
    for l in open(fn):
        if l[0]=='#':continue
        p,t=l.rstrip('\n').split('\t')[:2]
        if pages and p.split('.')[0] not in pages:continue
        if t[0]=='=':S.append([])
        elif t!='*':S[-1].append((int(t.rstrip('?'))-1)%100)
        else:S.append([])
    return [s for s in S if s]
def dec(n,o):r=min(n//26,3);return AZ[(n-26*r+o[r])%26]
def sc(S,o):
    t=[dec(n,o) for n in range(100)];x=0
    for s in S:
        p=''.join(t[n] for n in s)
        for i in range(len(p)-3):x+=LQ.get(p[i:i+4],FL)
    return x
def fit(S,starts=12,r=rnd):
    best=None
    for _ in range(starts):
        o=[r.randrange(26) for _ in range(4)];v=sc(S,o);ch=True
        while ch:
            ch=False
            for i in range(4):
                for k in range(26):
                    q=o[:];q[i]=k;w=sc(S,q)
                    if w>v:o,v,ch=q,w,True
        if best is None or v>best[0]:best=(v,o)
    return best
norm=lambda w:w.replace('j','i')
SHORT=set('de la el en que se los las por con no su al del un una lo me le es si ya mi sus fue ud'.split())
NAMES=set('veracruz aguilar millan carranza mexico columbus villa villista villistas tampico guadalaiara irapuato queretaro obregon campeche carmen orizaba cordoba ialapa puebla agustin candido venustiano wilson washington texas chihuahua sonora tuxpan minatitlan'.split())
lex={norm(w) for w,c in es.items() if len(w)>=4}|SHORT|NAMES
def cov(S,o):
    tot=0;out=[]
    for s in S:
        v=norm(''.join(dec(n,o) for n in s));n=len(v);b=[0]*(n+1);bk=[None]*(n+1)
        for i in range(1,n+1):
            b[i]=b[i-1];bk[i]=(i-1,0)
            for j in range(max(0,i-18),i-1):
                if v[j:i] in lex and b[j]+i-j>b[i]:b[i]=b[j]+i-j;bk[i]=(j,1)
        tot+=b[n];i=n;w=[]
        while i:j,h=bk[i];w.append(v[j:i].upper() if h else '['+v[j:i]+']');i=j
        out.append(' '.join(w[::-1]))
    return tot/sum(map(len,S)),out
def test(name,Sfit,Stest,nc=200):
    v,o=fit(Sfit);c,out=cov(Stest,o);W=[]
    for k in range(nc):
        p=list(range(100));rnd.shuffle(p);f=[[p[n] for n in s] for s in Sfit];g=[[p[n] for n in s] for s in Stest]
        W.append(cov(g,fit(f,3)[1])[0])
    print('==',name,'groups fit',sum(map(len,Sfit)),'test',sum(map(len,Stest)));print('a =',[ (26*i+(-o[i])%26)+1 for i in range(4)])
    print('coverage %.4f controls max %.4f mean %.4f'%(c,max(W),sum(W)/nc),'PASS' if c>=.85 and c>=max(W)+.30 else 'FAIL',flush=True)
    print('\n'.join(out),flush=True)
if __name__=='__main__':
    t2=D+'transcription_T2_p12_p13.tsv';t3=D+'transcription_T3_campeche_p21-23.tsv'
    test('T2 fit p.12 / held-out p.13',load(t2,{'12'}),load(t2,{'13'}))
    test('T2 p.12',load(t2,{'12'}),load(t2,{'12'}))
    test('T3 fit p.21 / held-out p.22-23',load(t3,{'21'}),load(t3,{'22','23'}))
    test('T3 whole',load(t3),load(t3))
    test('T1 (expected to fail)',load(D+'transcription_T1_p14_p10.tsv'),load(D+'transcription_T1_p14_p10.tsv'))
