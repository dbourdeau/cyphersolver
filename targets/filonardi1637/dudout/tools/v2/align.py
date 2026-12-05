# Alignement Viterbi chiffré (6 retirés, jetons de 2 chiffres) ↔ clair, sous clé partielle.
import sys,json,os
from collections import defaultdict
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import pairs_construction
NOM={}
U3A,U3B=float(os.environ.get("U3A","-9")),float(os.environ.get("U3B","0.25"))
def load_key(p):
    global NOM
    K=json.load(open(p)); NOM=K.get('nomen',{}) if 'values' in K else {}
    return K['values'] if 'values' in K else K
UNK={0:-3.0,1:-2.5,2:-3.5,3:-5.0,4:-6.5}
def lp(K,tok,ch,kmax):
    if tok in K:
        if ch in K[tok]: return 0.0
        return -10.0
    if len(ch) in UNK: return UNK[len(ch)]
    return -6.5-1.2*(len(ch)-4)   # code de nomenclateur (mot entier)
def align(C,P,K,mode='g',band=90,kmax=12):
    C=C.replace('6',''); n,m=len(C),len(P); NEG=-1e18
    best=[dict() for _ in range(n+1)]; bp=[dict() for _ in range(n+1)]
    best[0][0]=0; bp[0][0]=None
    if mode=='s':
        for i in range(1,n): best[i][0]=-0.15*i; bp[i][0]=None
    for i in range(n):
        for j,v in list(best[i].items()):
            exp=int(i*m/n)
            cands=[(1,0,-7.0,'#')]
            if i+2<=n:
                for k in range(0,kmax+1):
                    if j+k>m: break
                    cands.append((2,k,None,P[j:j+k]))
            if i+3<=n:
                c3=C[i:i+3]
                for k in range(3,15):
                    if j+k>m: break
                    ch=P[j:j+k]
                    if c3 in NOM: l3=0.5 if ch in NOM[c3] else None
                    else: l3=U3A-U3B*k
                    if l3 is not None: cands.append((3,k,l3,ch))
            if mode=='s' and j==m and i+2<=n: cands.append((2,0,-0.3,'#END'))
            for di,dj,l,ch in cands:
                ni,nj=i+di,j+dj
                if mode=='g' and abs(nj-int(ni*m/n))>band: continue
                if l is None: l=lp(K,C[i:i+2],ch,kmax)
                w=v+l
                if w>best[ni].get(nj,NEG): best[ni][nj]=w; bp[ni][nj]=(i,j,ch)
    i,j=n,m; al=[]
    if m not in best[n]: return None
    while bp[i].get(j) is not None:
        pi,pj,ch=bp[i][j]; al.append((C[pi:i],ch)); i,j=pi,pj
    al.reverse(); return al
if __name__=='__main__':
    K=load_key(sys.argv[1]); out=sys.argv[2]
    st=defaultdict(lambda: defaultdict(int)); res={}
    only=os.environ.get('PAIRS','').split(',') if os.environ.get('PAIRS') else None
    for name,C,P,mode in pairs_construction():
        if only and not any(name.startswith(o) for o in only): continue
        al=align(C,P,K,mode); res[name]=al
        for t,c in al:
            if len(t)>=2 and c not in('#','#END'): st[t][c]+=1
    json.dump(res,open(out,'w'))
    for name,al in res.items():
        print('==',name); print(' '.join((f'{t}={c}' if t in K else f'[{t}={c}]') for t,c in al)); 
    print('--- stats')
    for t in sorted(st):
        top=sorted(st[t].items(),key=lambda x:-x[1])[:6]
        if len(t)==2 or sum(st[t].values())>=2: print(t,'K='+'/'.join(K.get(t,NOM.get(t,['?']))),top)
