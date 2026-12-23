import sys,re,math,random,collections,unicodedata
sys.path.insert(0,sys.argv[1]); import lignes
key=dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[2]) if l.strip() and l[0]!='#')
t=''
for f in sys.argv[3:]:
    s=open(f,encoding='utf8',errors='ignore').read(); s=s[s.find('*** START'):s.find('*** END')]; t+=s
t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if 'a'<=c<='z' or c.isspace()).replace('v','u').replace('j','i')
t=re.sub(r'\s+','',t); print('corpus letters',len(t))
c3=collections.Counter(t[i:i+3] for i in range(len(t)-2)); c2=collections.Counter(t[i:i+2] for i in range(len(t)-1))
def lp(s): return math.log10((c3[s]+.1)/(c2[s[:2]]+2.6))
def norm(v): return re.sub('[^a-z]','',v.replace('v','u'))
def score(runs,k):
    tot=n=0
    for r in runs:
        for seg in ' '.join(k.get(x,'|') if x in k else '|' for x in r.split()).split('|'):
            s=norm(seg.replace(' ',''))
            for i in range(len(s)-2): tot+=lp(s[i:i+3]); n+=1
    return tot/n if n else float('nan'),n
rnd=random.Random(22121490); ks=list(key); vs=[key[k] for k in ks]
for name,T,pg in(('A main',lignes.A,('40r','41r','44r')),('B control',lignes.B,('40r','41r','44r')),('A 16r',lignes.A,('16r',)),('B 16r',lignes.B,('16r',))):
    runs=[r for p in pg for r in T[p]]; tk=[x for r in runs for x in r.split()]
    cov=sum(x in key for x in tk)/len(tk); s,n=score(runs,key); w=[]
    for _ in range(2000):
        v=vs[:]; rnd.shuffle(v); w.append(score(runs,dict(zip(ks,v)))[0])
    m=sum(w)/len(w); sd=(sum((x-m)**2 for x in w)/len(w))**.5
    print(f'{name}: tokens {len(tk)} coverage {cov:.3f} score {s:.3f} (n={n}) controls mean {m:.3f} sd {sd:.3f} best {max(w):.3f} rank {1+sum(x>=s for x in w)}/2001 z {(s-m)/sd:.2f}')
    if name[0]=='B' or 1: print('   ',' / '.join(''.join(key.get(x,'['+x+']') for x in r.split()) for r in runs))
