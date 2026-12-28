import csv,random,re,itertools,collections,json
def n(s):
    s=s.lower().replace('ij','y').replace('ae','aa').replace('z','s').replace('v','u') if False else s.lower().replace('ij','y').replace('z','s')
    return re.sub('[^a-z]','',s)
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
S=[(r[0].split(),r[1]) for r in list(csv.reader(open('pairs.tsv'),delimiter='\t'))[1:]]
S=[s for s in S if s[1][0]!='#']
# valeurs par groupe a l'interieur d'un segment epele : coupe manuelle (alignement a la main)
SP=json.load(open('split.json'))
def vals(g,c):
    if len(g)==1: return [c]
    v=SP[' '.join(g)]; assert len(v)==len(g) and n(''.join(v))==n(c),(g,c,v); return v
def derive(seg):
    k=collections.defaultdict(collections.Counter)
    for g,c in seg:
        for a,v in zip(g,vals(g,c)): k[a][v]+=1
    return {a:x.most_common(1)[0][0] for a,x in k.items()}
def acc(seg,k):
    L=sum(len(n(c)) for g,c in seg); D=sum(min(len(n(c)),ed(n(''.join(k.get(a,'') for a in g)),n(c))) for g,c in seg)
    return max(0,1-D/L) if L else float('nan')
def wit(seg,k,R):
    ks=list(k); b=[]
    for _ in range(200):
        v=[k[a] for a in ks]; R.shuffle(v); b.append(acc(seg,dict(zip(ks,v))))
    return max(b)
if __name__=='__main__':
    R=random.Random(4430); ix=list(range(len(S))); R.shuffle(ix); h=len(ix)//2
    T=[S[i] for i in sorted(ix[:h])]; H=[S[i] for i in sorted(ix[h:])]
    k=derive(T); a=acc(H,k); w=wit(H,k,R)
    print('segments',len(S),'cle',len(T),'ecart',len(H),'groupes ecart',sum(len(g) for g,c in H),'dont dans la cle',sum(x in k for g,c in H for x in g))
    print('A = %.3f ; meilleur temoin %.3f ; reussite %s'%(a,w,a>=.85 and a>=w+.3))
    B=[s for s in H if all(x in k for x in s[0])]
    print('B : %d segments, %d caracteres, accord %.3f ; meilleur temoin %.3f'%(len(B),sum(len(n(c)) for g,c in B),acc(B,k),wit(B,k,R)))
    for g,c in B: print('   ',' '.join(g),'|',c,'|',''.join(k[x] for x in g))
    K=derive(S)
    ser=collections.defaultdict(list)
    for x,v in K.items():
        m=re.match(r"([^\d]*)(\d+)(~?)$",x)
        if (m[1] or int(m[2])>205) and not (m[1]=='' and int(m[2])<=205) and m[1]!=':': ser[m[1] or 'nu'].append((int(m[2]),n(v)))
    def mono(s):
        g=t=0
        for v in s.values():
            for (a,b),(c,d) in itertools.combinations(sorted(v),2):
                if b!=d: t+=1; g+=b<d
        return g,t
    g,t=mono(ser); bw=0
    for _ in range(200):
        q={}
        for x,v in ser.items():
            z=[b for a,b in v]; R.shuffle(z); q[x]=list(zip([a for a,b in v],z))
        G,U=mono(q); bw=max(bw,G/U)
    print('C : %d/%d = %.3f ; meilleur temoin %.3f'%(g,t,g/t,bw))
    for x,v in ser.items(): print('  ',x,' '.join(f'{a}:{b}' for a,b in sorted(v)))
    # cles existantes : accord sur tous les segments, meilleure serie de la cle pour chacune de nos marques (choix favorable a la cle)
    def rd(f): return [l for l in csv.reader((l for l in open(f) if l[0]!='#'),delimiter='\t')][1:]
    ext={}
    d=collections.defaultdict(dict)
    for r in rd('src/larrey1748/key.tsv'): d[r[0]][r[1]]=r[2]
    ext['larrey1748']=d
    for t in ('deswart1748','deswart1745'):
        d=collections.defaultdict(dict)
        for r in rd(f'src/{t}/'+('key_book.tsv' if t=='deswart1748' else 'key.tsv')):
            m=re.match(r'(\d+)(\D*)$',r[1])
            if m: d[r[0]+m[2]].setdefault(m[1],r[3 if t=='deswart1748_' else 2].replace('_',' '))
        ext[t]=d
    d=collections.defaultdict(dict)
    for r in rd('src/keppel1728/key.tsv'): d[r[0]][r[1].rstrip('^')]=r[2]
    ext['keppel1728']=d
    for t,d in ext.items():
        marks=sorted({re.match(r'\D*',x)[0]+('L' if re.match(r'\d',x) and int(x.rstrip('~'))<206 else '') for g,c in S for x in g}); tot={}
        for m in marks:
            best=(0,None)
            for s,tb in d.items():
                k={}
                for g,c in S:
                    for x in g:
                        y=re.match(r'\D*',x)[0]; num=x[len(y):].rstrip('~'); mm=y+('L' if y=='' and int(num)<206 else '')
                        if mm==m and num in tb: k[x]=tb[num]
                sel=[s0 for s0 in S if any((x in k) for x in s0[0])]
                a=sum(len(n(c))-min(len(n(c)),ed(n(''.join(k.get(x,'') for x in g)),n(c))) for g,c in sel)
                if a>best[0]: best=(a,s,k)
            if best[1]: tot.update(best[2])
        print('cle existante',t,'series',{s:len(x) for s,x in d.items()},'groupes couverts',len(tot),'accord favorable %.3f'%acc(S,tot),'temoin %.3f'%wit(S,tot,R))
