import json,sys,random,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=s.replace('&','et').rstrip('.')
    return s
t=json.load(open(sys.argv[1])); pairs=[];unc=0
for l in open(sys.argv[2]):
    if l.startswith('#') or not l.strip(): continue
    p=l.split()
    if p[-1]=='?': unc+=1; continue
    pairs.append((p[0],' '.join(p[1:])))
def ok(vals,g,len_):
    g=norm(g); V=[norm(v) for v in vals]
    if g in V: return True
    if len_: return any(v.startswith(g) or g.startswith(v) for v in V if len(min(v,g,key=len))>=2)
    return False
def meas(tab,len_):
    cov=[(n,g) for n,g in pairs if n in tab]
    a=sum(ok(tab[n],g,len_) for n,g in cov)
    return len(cov),a
N=len(pairs)
for len_ in (False,True):
    c,a=meas(t,len_)
    keys=list(t); vals=[t[k] for k in keys]; rnd=random.Random(1); acc=[]
    for i in range(2000):
        rnd.shuffle(vals); tp=dict(zip(keys,vals)); cc,aa=meas(tp,len_); acc.append(aa/cc)
    print(f"{'lenient' if len_ else 'strict'}: N={N} excl={unc} cov={c}/{N}={c/N:.3f} acc={a}/{c}={a/c:.3f} perm mean={sum(acc)/len(acc):.3f} max={max(acc):.3f} max200={max(acc[:200]):.3f}")
    if not len_:
        print(' uncovered:',sorted({n for n,g in pairs if n not in t}), ' discord:',[(n,g,t[n]) for n,g in pairs if n in t and not ok(t[n],g,False)])
