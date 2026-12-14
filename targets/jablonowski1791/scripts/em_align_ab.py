"""EM alignment of cipher groups to the period gloss (continuous letter stream), System B nomenclator.
Each group emits a substring (0..LMAX letters) of the normalised gloss, monotonically. Soft EM, banded.
usage: python3 -I em_align.py <out_prefix> <tx files...>
Writes <out>_align.tsv (Viterbi per occurrence) and <out>_values.tsv (per token: modal value, counts)."""
import sys, math, re, unicodedata, collections
import os
NULLP=float(os.environ.get('NULLP','2e-3'))
LMAX=10; BAND=70; ITERS=40; ALPHA=0.5
def norm(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    t=t.replace('œ','oe').replace('æ','ae'); return re.sub(r'[^a-z]','',t)
def load(files):
    units=[]
    for f in files:
        cur=None; name=f.split('/')[-1][:-4]
        for l in open(f,encoding='utf-8'):
            l=l.rstrip('\n')
            if not l or l.startswith('#'): continue
            k,rest=l[0],l[2:]
            if k=='P': cur={'name':rest.strip(),'g':'','c':[]}; units.append(cur)
            elif k in 'GC' and cur is None: cur={'name':name,'g':'','c':[]}; units.append(cur)
            if k=='G' and not rest.startswith('(no gloss'): cur['g']+=' '+rest
            elif k=='C': cur['c']+=[x for x in rest.split() if x not in ('-','--') and not (776<=int(x.split('_')[0].rstrip('?'))<=999)]
    for u in units: u['p']=norm(u['g'])
    return [u for u in units if u['p'] and u['c']]
def base(l): return NULLP if l==0 else math.exp(-2.2)*2.2**l/math.factorial(l)*(1/9.0)**l
LB=[math.log(base(l)) for l in range(LMAX+1)]
def lse(a,b):
    if a==-1e300: return b
    if b==-1e300: return a
    m=max(a,b); return m+math.log(math.exp(a-m)+math.exp(b-m))
EDGE=math.log(0.004)  # per skipped gloss letter at the start/end
# First-letter sections of the one-part alphabetical nomenclator, set from the key v1 audited anchors (training only).
SECT=[(360,419,'p'),(420,444,'q'),(445,479,'r'),(480,524,'s'),(525,556,'t'),(557,639,'uvxyz'),(640,699,'a'),(700,723,'b'),
 (724,775,'c'),(1050,1074,'c'),(1075,1115,'d'),(1116,1170,'e'),(1171,1194,'f'),(1195,1220,'g'),(1221,1239,'h'),
 (2000,2035,'i'),(2036,2060,'l'),(2061,2100,'m'),(2101,2124,'n'),(2125,2199,'o')]
ABPEN=math.log(float(os.environ.get('ABPEN','1e-4')))
_al={}
def allowed(t):
    if t in _al: return _al[t]
    n=int(re.sub(r'[^0-9].*','',t)); r=None
    for lo,hi,L in SECT:
        if lo<=n<=hi: r=L
    _al[t]=r; return r
def logp(counts,tot,t,s):
    c=counts.get(t,{}).get(s,0.0); n=tot.get(t,0.0)
    lp=math.log((c+ALPHA*base(len(s)))/(n+ALPHA))
    if s:
        L=allowed(t)
        if L and s[0].replace('j','i').replace('v','u') not in L and s[0] not in L: lp+=ABPEN
    return lp
def fb(u,counts,tot,exp_counts,viterbi=False):
    c=u['c']; p=u['p']; n=len(c); m=len(p); NEG=-1e300
    def ok(i,j):
        d=i*m/max(n,1); return d-BAND<=j<=d+BAND
    F=[dict() for _ in range(n+1)]
    for j in range(0,m+1):
        if ok(0,j): F[0][j]=EDGE*j
    for i in range(n):
        for j,v in F[i].items():
            for l in range(0,LMAX+1):
                if j+l>m: break
                if not ok(i+1,j+l): continue
                sc=v+logp(counts,tot,c[i],p[j:j+l])
                if viterbi:
                    if sc>F[i+1].get(j+l,(NEG,))[0] if isinstance(F[i+1].get(j+l),tuple) else True:
                        pass
                F[i+1][j+l]=lse(F[i+1].get(j+l,NEG),sc) if not viterbi else max(F[i+1].get(j+l,NEG),sc)
    Z=NEG
    for j,v in F[n].items(): Z=(lse(Z,v+EDGE*(m-j)) if not viterbi else max(Z,v+EDGE*(m-j)))
    if viterbi:
        # backtrack
        jbest=max(F[n],key=lambda j:F[n][j]+EDGE*(m-j)); out=[]; j=jbest
        for i in range(n,0,-1):
            best=None
            for l in range(0,LMAX+1):
                jp=j-l
                if jp<0: break
                if jp in F[i-1]:
                    sc=F[i-1][jp]+logp(counts,tot,c[i-1],p[jp:j])
                    if best is None or sc>best[0]: best=(sc,jp)
            out.append((c[i-1],p[best[1]:j],best[1])); j=best[1]
        return Z,out[::-1]
    B=[dict() for _ in range(n+1)]
    for j in F[n]: B[n][j]=EDGE*(m-j)
    for i in range(n-1,-1,-1):
        for j in F[i]:
            acc=NEG
            for l in range(0,LMAX+1):
                if j+l>m: break
                if (j+l) in B[i+1]:
                    acc=lse(acc,logp(counts,tot,c[i],p[j:j+l])+B[i+1][j+l])
            B[i][j]=acc
    for i in range(n):
        for j,v in F[i].items():
            for l in range(0,LMAX+1):
                if j+l>m: break
                if (j+l) in B[i+1]:
                    s=p[j:j+l]; post=math.exp(v+logp(counts,tot,c[i],s)+B[i+1][j+l]-Z)
                    if post>1e-4:
                        d=exp_counts.setdefault(c[i],{}); d[s]=d.get(s,0)+post
    return Z,None
def main():
    out=sys.argv[1]; units=load(sys.argv[2:])
    print('units',len(units),'groups',sum(len(u['c']) for u in units),'letters',sum(len(u['p']) for u in units))
    counts={}; tot={}
    for it in range(ITERS):
        ec={}; LL=0
        for u in units: Z,_=fb(u,counts,tot,ec); LL+=Z
        counts=ec; tot={t:sum(d.values()) for t,d in ec.items()}
        print('iter',it,'LL %.1f'%LL, flush=True)
    rows=[]; per=collections.defaultdict(list)
    for u in units:
        Z,al=fb(u,counts,tot,{},viterbi=True)
        for k,(t,s,j) in enumerate(al): rows.append((u['name'],k,t,s)); per[t].append((s,u['name']))
    with open(out+'_align.tsv','w') as f:
        f.write('unit\tpos\ttoken\tvalue\n'); [f.write('\t'.join(map(str,r))+'\n') for r in rows]
    with open(out+'_values.tsv','w') as f:
        f.write('token\tn\tmodal\tn_modal\tn_units_modal\tall\n')
        for t in sorted(per,key=lambda x:(-len(per[x]),x)):
            cnt=collections.Counter(s for s,_ in per[t]); mv,mn=cnt.most_common(1)[0]
            nu=len(set(un for s,un in per[t] if s==mv))
            f.write(f"{t}\t{len(per[t])}\t{mv}\t{mn}\t{nu}\t{dict(cnt)}\n")
main()
