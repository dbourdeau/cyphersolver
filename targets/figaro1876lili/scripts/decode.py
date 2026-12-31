import pathlib,datetime,collections
H=pathlib.Path(__file__).resolve().parent.parent
K={a:b.split('/')[0] for a,b,*_ in (l.rstrip('\n').split('\t') for l in open(H/'key.tsv',encoding='utf8'))}
n=collections.Counter(); T={}
for l in open(H/'cipher.tsv',encoding='utf8'):
    d,t=l.rstrip('\n').split('\t'); T[d]=t; out=[]
    for w in t.split():
        g=[]
        for c in w.lower():
            if c=='.': continue
            g.append(K.get(c,'['+c+']')); 
            if d!='1876-10-14': n[c]+=1
        out.append('-'.join(g)+('.' if w.endswith('.') else ''))
    print(d,'  '.join(out))
print('signs',sum(n.values()),'different',len(n),'used once',[c for c in n if n[c]==1],'without a value',[c for c in n if c not in K])
print('14 and 15 October differ at',[(i,a,b) for i,(a,b) in enumerate(zip(T['1876-10-14'],T['1876-10-15'])) if a!=b])
for d in ('1876-10-08','1876-10-14','1876-10-15','1876-10-22','1876-11-04','1876-11-12','1876-12-02'): print(d,datetime.date.fromisoformat(d).strftime('%A'))
