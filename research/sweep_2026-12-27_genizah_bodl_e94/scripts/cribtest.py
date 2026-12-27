"""Tests each reading hypothesis: fix the letters it gives, solve the rest, compare with real Genizah texts of the same length in
which the same number of signs has been revealed, and with random assignments of the same fixed letters to the same signs.
Usage: cribtest.py <workdir>   (always 40 controls: solve.py's header resets n)"""
import sys,os; WD=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 25
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.argv=['x',WD,'none']
exec(open(D+'/solve.py',encoding='utf8').read().split('if __name__')[0])
from texts_wrong_way_up import L1,L2,L3
sys.stdout.reconfigure(encoding='utf8')
def merged(drop,mp): return [[mp.get(x,x) for x in l if x not in drop] for l in (L1,L2,L3)]
HY={
 'Samaritan, all apart':(merged('X',{'Q':'P'}),{'t':'ט','9':'ב','m':'י','H':'ה','Z':'ל'}),
 'Samaritan, merged':(merged('X',{'Q':'P','A':'N','B':'9'}),{'t':'ט','9':'ב','m':'י','H':'ה','Z':'ל'}),
 'Samaritan, 9=resh':(merged('X',{'Q':'P','A':'N'}),{'t':'ט','9':'ר','m':'י','H':'ה','Z':'ל','B':'ב'}),
 'Samaritan, +nun,waw,ayin,gimel':(merged('X',{'Q':'P','A':'N'}),{'t':'ט','9':'ב','m':'י','H':'ה','Z':'ל','4':'נ','Y':'ו','V':'ע','7':'ג','B':'ב'} ),
 'Allah, all apart':(merged('XV',{'Q':'P'}),{'9':'א','m':'ל','E':'ה'}),
 'Allah, t=T':(merged('XV',{'Q':'P','t':'T'}),{'9':'א','m':'ל','E':'ה'}),
 'Allah, t=T, A=N':(merged('XV',{'Q':'P','t':'T','A':'N'}),{'9':'א','m':'ל','E':'ה'}),
 'Allah, E and H both he':(merged('XV',{'Q':'P','E':'H'}),{'9':'א','m':'ל','H':'ה'}),
}
def run(tx,fx,C=800,steps=2500,k=3):
    if 'B' in fx and '9' in fx and fx['B']==fx['9']: tx=[['9' if x=='B' else x for x in l] for l in tx]; fx={a:b for a,b in fx.items() if a!='B'}
    ct,m=enc([x for l in tx for x in l]); return ct,m,solve(ct,C=C,steps=steps,fixed={m[a]:IX[b] for a,b in fx.items() if a in m})[:k],[len(l) for l in tx],fx
H=[lines[i] for i in hold]
def realtext(N):
    while 1:
        i=int(rng.integers(0,len(H)-6)); t='';j=i
        while len(t)<N and j<len(H): t+=H[j]; j+=1
        t=t[:N]
        if len(t)==N and 15<=len(set(t))<=20: return t
import collections
for name,(tx,fx) in HY.items():
    ct,m,top,br,fx=run(tx,fx,1500,5000,6); N=len(ct); ours=top[0][0]/N
    print('##',name,'signs',N,'classes',len(m),'fixed signs',sum(int((ct==m[a]).sum()) for a in fx if a in m))
    for s,p in top: print(f'   {s/N:.3f}',show(p,ct,br))
    cov=sorted([int((ct==m[a]).sum()) for a in fx if a in m],reverse=True); R=[];Ac=[]
    for q in range(n):           # real texts, revealing letters with about the same counts
        t=realtext(N); c,mm=enc(t); cnt=collections.Counter(t); fxr={}
        for k in cov:
            a=min((x for x in cnt if mm[x] not in fxr),key=lambda x:abs(cnt[x]-k)); fxr[mm[a]]=IX[a]
        o=solve(c,C=800,steps=2500,fixed=fxr)[0]; R.append(o[0]/N); tr=np.array([IX[x] for x in t]); Ac.append(float((o[1][c]==tr).mean()))
    S=[]
    for q in range(n):           # same text, same letters, dealt to random classes instead
        ks=rng.permutation(len(m))[:len(cov)]; S.append(solve(ct,C=800,steps=2500,fixed=dict(zip([int(k) for k in ks],[IX[b] for a,b in fx.items() if a in m])))[0][0]/N)
    R=np.array(R);S=np.array(S)
    print(f'   real texts: best {R.mean():.3f} sd {R.std():.3f} min {R.min():.3f}; real texts as low as ours: {(R<=ours).sum()}/{n}; solver right in >=80% of signs: {(np.array(Ac)>=.8).sum()}/{n}')
    print(f'   random dealing of the same letters: best {S.mean():.3f} sd {S.std():.3f} max {S.max():.3f}; as good as ours: {(S>=ours).sum()}/{n}',flush=True)
