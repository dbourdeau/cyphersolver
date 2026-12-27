import zipfile,re,unicodedata as U,json,collections,random
def cop(z):
    out=[]
    Z=zipfile.ZipFile(z)
    for n in Z.namelist():
        t=Z.read(n).decode('utf8','replace')
        g=re.findall(r'norm_group="([^"]+)"',t)
        if not g:
            g=[x for x in re.sub(r'<[^>]+>',' ',t).split()]
        out+=g
    s=''.join(out); s=U.normalize('NFD',s).lower()
    return ''.join(c for c in s if '\u2c80'<=c<='\u2cb1' or '\u03e2'<=c<='\u03ef' or c in 'ⲁ')
for a in ('nt','bo'):
    s=cop('../corp/%s.zip'%a); open(a+'.txt','w',encoding='utf8').write(s); c=collections.Counter(s); print(a,len(s),' '.join('%s%.1f'%(k,100*v/len(s)) for k,v in c.most_common(34)))
g=U.normalize('NFD',open('../corp/greek.txt',encoding='utf8').read().lower()).replace('ς','σ'); g=''.join(c for c in g if 'α'<=c<='ω'); open('gr.txt','w',encoding='utf8').write(g); print('gr',len(g))
seq=[l.split()[1:] for l in open('tr.txt') if l[0]!='#']
T=[t for l in seq for t in l]; S=[t for t in T if not t.endswith('?')]
c=collections.Counter(S); n=len(S); print(len(T),n,len(c),'IC*',round(sum(v*(v-1) for v in c.values())/n/(n-1)*len(c),2),'IC',round(sum(v*(v-1) for v in c.values())/n/(n-1),4)); print(c.most_common())
b=collections.Counter(); d=0;e=0
for l in seq:
    for x,y in zip(l,l[1:]):
        if '?' in x+y: continue
        b[x,y]+=1; d+=x==y
print('doubles',d,'pairs',sum(b.values()),b.most_common(20))
