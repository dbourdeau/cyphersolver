"""Planted tests for wordmaps.py and nums2.py (mixed). usage: recall_maps.py flat_file vocab_dir
Real pages have 3, 6 or 12 words (5+ letters) changed: Greek or runic letters misread as Latin, letter pairs swapped, dots for vowels; or numbers put between words. Share of pages whose score passes the cut-off."""
import sys,re,tempfile,gzip,os,random,collections,fl,wordmaps as W,nums2 as N
f,v=sys.argv[1:3];W.init(v);r=random.Random(5);B=[]
for b in fl.books(f):
    if len(b.L)>600:B.append(b.L[200:225])
    if len(B)>=60:break
inv=lambda s:dict(zip(*reversed(s.split('>'))))
SY={'greek capitals':('maps',inv('hpcy>ersu')),'greek small':('maps',inv('unp>ner')),'runes a':('maps',inv('mfnxhp>eaugcu')),'pairs swapped':('maps',None),'dots':('dots','.')}
def enc(w,k,m):
    if k=='dots':return re.sub('[aeiou]','.',w)
    if k=='pairs swapped':return ''.join(w[i+1:i+2]+w[i] for i in range(0,len(w),2))
    return ''.join(m.get(c,c) for c in w)
d=tempfile.mkdtemp();p=os.path.join(d,'p.tx.gz')
for k,(e,m) in SY.items():
    for n in(3,6,12):
        with gzip.open(p,'wt',encoding='utf8') as o:
            for i,L in enumerate(B):
                T=[l.split() for l in L];Q=[(a,c) for a,l in enumerate(T) for c,w in enumerate(l) if w.isascii() and w.isalpha() and w.islower() and 5<=len(w)<=11 and enc(w,k,m or {})!=w]
                for a,c in r.sample(Q,min(n,len(Q))):T[a][c]=enc(T[a][c],k,m)
                o.write(f'\x01b{i}\t1300\tLatin\tm{i}\n\x02p1\n'+'\n'.join(' '.join(l) for l in T)+'\n')
        S=collections.defaultdict(float)
        for q in W.work(p):
            if (q[0],q[3])in((2,k),(0,'dots')) and (q[3]==k):S[q[4]]=max(S[q[4]],q[1])
        print(k,n,'words',{t:round(sum(s>=t for s in S.values())/len(B),2) for t in(14,20,30,45)},flush=True)
for n in(6,10,16):
    with gzip.open(p,'wt',encoding='utf8') as o:
        for i,L in enumerate(B):
            T=[l.split() for l in L[:8]]
            for _ in range(n):l=r.choice([l for l in T if len(l)>2]);l.insert(r.randrange(1,len(l)),str(r.choice([12,17,23,31,44,58,62,75,86,93])))
            o.write(f'\x01b{i}\t1300\tLatin\tm{i}\n\x02p1\n'+'\n'.join(' '.join(l) for l in T)+'\n')
    q=[z for z in N.work(p) if z[0]==1];print('numbers among words',n,'of them',{t:round(sum(z[1]>=t for z in q)/len(B),2) for t in(5,10,14)},flush=True)
