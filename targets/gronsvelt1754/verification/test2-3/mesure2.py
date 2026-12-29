import csv,random,re,collections
def n(s):
    return re.sub('[^a-z]','',s.lower().replace('ij','y').replace('z','s').replace('ae','aa'))
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
R0=[r for r in csv.reader(open('pairs2.tsv'),delimiter='\t')][1:]
P=[(int(a),g,v) for a,g,v in R0 if v!='?' and v[0]!='#']
def key(ps):
    d=collections.defaultdict(set)
    for _,g,v in ps: d[g].add(v)
    return {g:min(sorted(v),key=lambda t:(len(n(t)),t)) for g,v in d.items()}
def place(vals,t):
    b=[0]*(len(t)+1)
    for v in vals:
        c=b[:]
        for i in range(1,len(t)+1):
            c[i]=max(b[i],c[i-1])
            if i>=len(v) and t[i-len(v):i]==v: c[i]=max(c[i],b[i-len(v)]+len(v))
        b=c
    return b[-1]
if __name__=='__main__':
    R=random.Random(4431)
    T=[p for p in P if p[0]%2]; H=[p for p in P if not p[0]%2]; k=key(T)
    S=[p for p in H if p[1] in k]
    f=lambda k:1-sum(min(len(n(v)),ed(n(k[g]),n(v))) for _,g,v in S)/sum(len(n(v)) for _,g,v in S)
    ks=list(k); w=[]
    for _ in range(200):
        q=[k[a] for a in ks]; R.shuffle(q); w.append(f(dict(zip(ks,q))))
    a=f(k); print(f"Mesure 2 : apprentissage {len(T)}, ecart {len(H)}, presents dans la cle {len(S)}, absents comptes a part {len(H)-len(S)} ; caracteres {sum(len(n(v)) for _,g,v in S)} ; accord {a:.3f} ; meilleur temoin {max(w):.3f} ; reussite {a>=.85 and a>=max(w)+.3}")
    print(' ecarts :',[(g,k[g],v) for _,g,v in S if n(k[g])!=n(v)])
