# refit of the two army tables on the SETTLED texts, without the held-back telegrams and without the telegrams found after freeze5
import sys,re,math
sys.path.insert(0,'.');sys.argv=['x']
MAIN=0
exec(open('set2/joint.py').read())
HB=set(re.findall(r'f\d{4}_im\d{3}',open('freeze6_lot/LOT.txt').read().split('Besides')[0]))
NEW={'f7625_im865','f7625_im867'}   # parts of 867 were in freeze5: see README; 865 is new
CIV=re.compile('f8662|im664|im687|im692|f8780_im034|f6695_im564|f0170_im162|f0170_im185|f6208_im188|S09|f0170_im433$')
def tb(f): return {int(a):int(b) for a,b in (l.split() for l in open(f))}
T5={'T1':tb('freeze5/T1b.txt'),'T2':tb('freeze5/T2b.txt')}
def settled():
    L=open('set4/settled.txt').read().split('\n')
    for i,l in enumerate(L):
        if l[:1]!='@': continue
        h=l[1:].split('|')[0].split()
        if CIV.search(h[0]): continue
        q=re.sub(r'\[[^\]]*\]','|',L[i+1])
        segs=[[int(x) for x in re.findall(r'(?<!\d)\d{2}(?!\d)',p)] for p in q.split('|')]
        yield h[0],h[1].lower() if len(h)>1 else '?',int(h[2]) if len(h)>2 and h[2].isdigit() else 0,[s for s in segs if s],L[i+1]
S4={'T1':[x for x in S['T1'] if x[0] in 'ABH' or x[0]=='im433'],'T2':[x for x in S['T2'] if x[0] in 'CDEFG']}
TXT={}
for n,L,N,segs,l in settled():
    if n in HB or n=='f7625_im865': continue
    b={k:rank(T5[k],segs)[0] for k in T5}; k=max(b,key=lambda z:b[z][0]); s=b[k][1]
    h=(AL.index(L)-T5[k][N])%28 if L in AL and N in T5[k] else None
    S4[k].append((n,s,segs)); TXT[n]=(k,s,h,L,N,l,b[k][0])
def show(T,s,l): return re.sub(r'(?<!\d)(\d{2})(\?)?(?!\d)',lambda m:(AL[(T[int(m[1])]+s)%28] if int(m[1]) in T else '<%s>'%m[1])+(m[2] or ''),l)
if __name__=='__main__':
    TC={}
    for k in ('T1','T2'):
        T,ch=fit(T5[k],S4[k]); TC[k]=T
        print(k,'changed/added (old, new, margin)',ch)
        allx={x for _,_,g in S4[k] for s in g for x in s}
        print(k,'size',len(T),'still without value',sorted(allx-set(T)),'never seen',[x for x in range(10,100) if x not in allx and x not in T])
        open(f'set4/{k}c.txt','w').write('\n'.join(f'{x} {c}' for x,c in sorted(T.items()))+'\n')
        d={}
        for x,c in sorted(T.items()): d.setdefault(c,[]).append(x)
        print(k,{c:d.get(c) for c in range(28)})
    for n,(k,s,h,L,N,l,v) in TXT.items():
        print(f'@{n} {L}{N} {k} setting {s} heading {h} {"OK" if h==s else "**"} {v:.2f} |',re.sub(r' (?=[a-zCL~<?/])','',re.sub(r'\[[^\]]{60,}\]','[…]',show(TC[k],s,l))))
