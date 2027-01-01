"""Single measurement, see PROTOCOL.md. usage: python3 -I -B measure.py DIR (DIR holds lib.py, cles/, gel/, clair/, decisions.tsv)"""
import itertools,random,sys,os
sys.path.insert(0,sys.argv[1]); os.chdir(sys.argv[1]); from lib import *
SEED=19101231; N=200
T,_=load('cles')
S={f:sheet(f'gel/{f}.txt') for f in F}; L={f:clear(f'clair/{f}.txt') for f in F}
O={}
for f in F:
    a=alternatives('decisions.tsv',f); O[f]=[[c]+a.get(p,[]) for c,p in zip(S[f],places(f'gel/{f}.txt'))]
def strict(k,f):
    ev=[i for i,c in enumerate(S[f]) if c in k]; return sum(k[S[f][i]]==L[f][i] for i in ev),len(ev)
def wide(k,f):
    """generous to the table: a group agrees if any reading noted by the arbiter agrees"""
    ev=[i for i in range(len(S[f])) if any(c in k for c in O[f][i])]; return sum(any(k.get(c)==L[f][i] for c in O[f][i]) for i in ev),len(ev)
def q(x): return x[0]/x[1] if x[1] else 0
print('1. tables\nfolio\ttable\tagree\tevaluable\tS\tbest_witness\tcriterion\twide_agree\twide_evaluable\twide_S\twide_best_witness')
for f in F:
    for n in ['berriozabal1896','1896+1910']+[x for x in T if '1896' not in x]:
        t=T[n]; r=random.Random(SEED); W=[]
        for _ in range(N): v=list(t.values()); r.shuffle(v); W.append(dict(zip(t,v)))
        a=strict(t,f); b=max(q(strict(w,f)) for w in W); c=wide(t,f); d=max(q(wide(w,f)) for w in W)
        crit='too few' if a[1]<12 else ('met' if q(a)>=.85 and q(a)>=b+.30 else 'not met')
        print(f,n,*a,f'{q(a):.4f}',f'{b:.4f}',crit,*c,f'{q(c):.4f}',f'{d:.4f}',sep='\t')
print('\n2. pairs of sheets: numbers in common, and those with the same letter')
def vals(f):
    d={}
    for c,l in zip(S[f],L[f]): d.setdefault(c,set()).add(l)
    return d
for a,b in itertools.combinations(F,2):
    x,y=vals(a),vals(b); c=sorted(x.keys()&y.keys()); same=[k for k in c if x[k]&y[k]]
    print(f'{a}-{b}: common {len(c)}, same letter {len(same)}: '+' '.join(f"{k}={'/'.join(sorted(x[k]))}|{'/'.join(sorted(y[k]))}" for k in c))
print('\n3. inside a sheet: repeated numbers')
for f in F:
    n=[c for c in dict.fromkeys(S[f]) if S[f].count(c)>1]; v=vals(f)
    print(f, 'repeated',len(n),'one letter',sum(len(v[c])==1 for c in n),' '.join(f"{c}={'/'.join(sorted(v[c]))}" for c in n))
print('\n4. three-row structure: contradictory pairs of groups, best partition of the tens digits (rows of at most 3)')
def parts(x):
    if not x: yield []; return
    for k in range(min(3,len(x))):
        for c in itertools.combinations(x[1:],k):
            for p in parts([y for y in x[1:] if y not in c]):
                if len(p)<3: yield [(x[0],)+c]+p
def bad(C,P,ps):
    pr=list(itertools.combinations(range(len(C)),2)); base=sum(P[i]==P[j] and C[i]%10!=C[j]%10 for i,j in pr)
    pr=[(C[i]//10,C[j]//10,P[i]==P[j]) for i,j in pr if C[i]%10==C[j]%10]; best=None
    for p in ps:
        row={d:k for k,g in enumerate(p) for d in g}; s=base+sum((row[a]==row[b])!=e for a,b,e in pr)
        if best is None or s<best[0]: best=(s,p)
    return best
for f in F:
    ps=list(parts(sorted({c//10 for c in S[f]}))); r=random.Random(SEED); w=[]
    s,p=bad(S[f],L[f],ps)
    for _ in range(N): x=L[f][:]; r.shuffle(x); w.append(bad(S[f],x,ps)[0])
    print(f'{f}: contradictions {s}, witnesses min {min(w)} mean {sum(w)/N:.1f}, below all witnesses {s<min(w)}, partition {p}, partitions tried {len(ps)}')
