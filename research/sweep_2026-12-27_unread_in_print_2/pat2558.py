import re,sys,glob,unicodedata,os,collections
def norm(t):
    t=re.sub(r'-\s*\n\s*','',t)
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c)).replace('ς','σ')
    return ''.join(c for c in t if 'α'<=c<='ω')
def ok(s,p):
    m={};r={}
    for a,b in zip(s,p):
        if m.setdefault(b,a)!=a or r.setdefault(a,b)!=b: return False
    return True
P={'full22':'abacdedecfghgdihjifkal','full+s':'abacdedecfsghgdihjifkal','w1':'abacdedecf','w2':'ghgdihjifkal','w2-11':'ghgdihjifka','w2-10':'ghgdihjifk'}
T={};
for f in glob.glob('cat/*.txt'):
    n=norm(open(f,encoding='utf8',errors='replace').read())
    if len(n)>30000: T[os.path.basename(f)[:40]]=n
print({k:len(v) for k,v in T.items()}, sum(map(len,T.values())))
for k,p in P.items():
    c=collections.Counter()
    for f,n in T.items():
        L=len(p)
        # quick test on fixed equalities
        eq=[(i,p.index(ch)) for i,ch in enumerate(p) if p.index(ch)<i]
        for i in range(len(n)-L):
            if all(n[i+x]==n[i+y] for x,y in eq):
                s=n[i:i+L]
                if ok(s,p): c[(s,n[max(0,i-12):i]+'|'+s+'|'+n[i+L:i+L+12])]+=1
    print('##',k,p,len(c))
    for (s,x),v in c.most_common(40): print('  ',v,x)
