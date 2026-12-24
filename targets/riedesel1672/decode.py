import re,random,math,sys,unicodedata
K={}
for l in open('key_f4.tsv',encoding='utf8'):
    if l[0]=='#':continue
    a,b=l.rstrip('\n').split('\t')
    for n in b.split(): 
        assert int(n) not in K; K[int(n)]=a
assert sorted(K)==list(range(1,91))
f8=[19,22,17,39,6,46,29,24,18,68]; print('f8:',''.join(K[n] for n in f8), 'expected geistliche')
lines=[l.split() for l in open('f5_ciphertext.txt',encoding='utf8') if l[0]!='#']
seq=[]
for l in lines:
    out=[]
    for t in l:
        if t in('P1','P2'): out.append('== '+t);continue
        alts=t.replace('?','').split('/')
        r=[]
        for a in alts:
            if a.isdigit(): r.append(K[int(a)] if int(a)<=90 else '·')
            else: r.append({'SUN':'<K.in Schweden>','O':'<ReichsCantzlar>'}.get(a,'·'))
        if alts[0].isdigit() and int(alts[0])<=90: seq.append(int(alts[0]))
        out.append(r[0] if len(set(r))==1 else '['+'|'.join(r)+']')
    print(' '.join(out))
print('letter groups',len(seq))
if len(sys.argv)>1:
    s=unicodedata.normalize('NFKD',open(sys.argv[1],encoding='utf8',errors='ignore').read().lower())
    s=s.replace('ſ','s').replace('v','u').replace('j','i');s=re.sub('[^a-z]','',s);print('corpus letters',len(s))
    from collections import Counter
    c3=Counter(s[i:i+3] for i in range(len(s)-2));c2=Counter(s[i:i+2] for i in range(len(s)-2))
    def sc(k):
        t=''.join(k[n] for n in seq);return sum(math.log((c3[t[i:i+3]]+.1)/(c2[t[i:i+2]]+2.6)) for i in range(len(t)-2))/(len(t)-2)
    T=sc(K);random.seed(1672);v=list(K.values());R=[]
    for _ in range(5000):
        random.shuffle(v);R.append(sc(dict(zip(range(1,91),v))))
    m=sum(R)/5000;sd=(sum((x-m)**2 for x in R)/5000)**.5
    print(f'true {T:.3f} best shuffled {max(R):.3f} mean {m:.3f} sd {sd:.3f} keys>=true {sum(x>=T for x in R)}/5000')
