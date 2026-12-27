# Decoder with every text containing the token formula left out of training: best parse for each opening word of line 1.
import dec,sys
from dec import *
from concurrent.futures import ProcessPoolExecutor
sys.setrecursionlimit(10000)
A='ιμιονοτεμειεμουησαπαραλαω';base=dict(cost)
def job(x):
    lam,g=x;dec.LAM=lam;dec.sub=7.5*lam+1.2;dec.opt.clear()
    for (s,t),c in base.items():
        c*=lam
        if s and c<5.2: dec.opt[s].append((t,c))
    l='?'*g+A;n=len(l);E=dec.ch(l,6.5,3)
    T=[sorted(e,key=lambda x:x[2]-math.log(uni[x[1]]/N))[:500] for e in E]
    memo={}
    def V(i,p):
        if i==n: return 0.0,()
        k=(i,p)
        if k not in memo:
            b=(1e9,())
            for j,w,c in T[i]:
                q=c+big(p,w)
                if q>=b[0]: continue
                r=V(j,w)
                if q+r[0]<b[0]: b=(q+r[0],(w,)+r[1])
            memo[k]=b
        return memo[k]
    al=sorted(((c+big('<',w),w,j) for j,w,c in E[0]));first=al[:2500]+[z for z in al[2500:] if z[1]=='σημειον'];out=[]
    for pre,w,j in first:
        r=V(j,w)
        if r[0]<1e8: out.append((pre+r[0],w,l[:j],' '.join(r[1])))
    out.sort();rk=[i for i,o in enumerate(out) if o[1]=='σημειον' and o[3].startswith('οτ')]
    return lam,g,out[:5],(rk[0]+1,out[rk[0]]) if rk else None
if __name__=='__main__':
    print('pair counts in training: σημειον οτε',bi.get(('σημειον','οτε'),0),'| σημειον οτι',bi.get(('σημειον','οτι'),0))
    with ProcessPoolExecutor(9) as ex:
        for lam,g,o,s in ex.map(job,[(lam,g) for g in(2,1,3) for lam in(.35,.55,.8)]):
            print(f'spelling {lam} gap {g}: σημειον οτ. ranks',s[0] if s else 'absent',f'({s[1][0]:.1f})' if s else '')
            for a in o: print(f'   {a[0]:.1f} {a[1]} [{a[2]}] {a[3]}')
