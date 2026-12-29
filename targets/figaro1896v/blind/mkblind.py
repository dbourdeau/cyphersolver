import json,random,re,collections,sys
B=sys.argv[1]
src=open('../scripts/read.py',encoding='utf-8').read();ns={};exec(src[:src.index('cnt=')],ns)
A,X,XB,FIX,Dd,C,code=[ns[k] for k in('A','X','XB','FIX','D','C','code')]
STRICT={k:A[k] for k in('ako','erzo','ezi','driko','drilo','frada','larto')}
def num(w):
    m=re.fullmatch('ba(.)o|be(.)a|bi(.)u|bo(.)i',w)
    if m:
        i=[k for k in range(4) if m[k+1]][0];return i*17+C.index(m[i+1])+1
ODD='kleur rhhm myvyl zuvly licm joc nbyke nyvro nlea mir dibro dazo alepo ergoe ador erto galkio cego ceco arejo'.split()
def one(w,K):
    w=w.lower().strip('.,');w=FIX.get(w,w)
    if w=='ézi':w='ezi'
    if w=='flézo':w='flezo'
    if w=='anodrilo':return one('ano',K)+' '+one('drilo',K)
    m=re.fullmatch('a([bcdfgj])o',w)
    if m:return Dd[m[1]]
    n=num(w)
    if n:return '[lettre reçue n°%d]'%n
    if w in X:return X[w]
    if w in XB:return XB[w]
    if w in K:return K[w]
    if code.fullmatch(w) or w in ODD:return w.upper()
    return w
MO={'08':'août','09':'septembre','10':'octobre'}
def V(K):
    o=[]
    for l in open('../transcription.txt',encoding='utf-8'):
        d,*w=l.split();o.append('%d %s 1896: '%(int(d[2:4]),MO[d[:2]])+' '.join(one(x,K) for x in w))
    return o
# control: writer Y7, content and function words coded so that about a third stays readable, as in V
D=json.load(open('ads2.json',encoding='utf-8'));rng=random.Random(77)
S=[(d,[w for w in re.sub(r"[.,!-]",' ',b.replace("'","' ")).split()]) for d,a,b in D if a=='Y7'];S=[(d,w) for d,w in S if 5<=len(w)<=30][:62]
c=collections.Counter(w for _,s in S for w in s);N=sum(c.values());el=[w for w,n in c.items() if len(w)>1 and w.replace("'",'').isalpha() and not w.endswith("'")]
el.sort(key=lambda w:-c[w]*rng.uniform(.35,1));known=[];coded=[];tot=0
for w in el:
    if tot>.62*N:break
    coded.append(w);tot+=c[w]
fam=['bal','tro','ker','pli','sog','vun','zel','hir','mod','cla'];cs='bcdfghjklmnprstvxz';names=[f+x+v for f in fam for x in cs for v in 'ao'];rng.shuffle(names)
key={w:names[i].upper() for i,w in enumerate(coded)}
# seeds of the same size as V's certain words: a few frequent ones given
seed=set(rng.sample(sorted(coded,key=lambda w:-c[w])[:40],8))
def ctl(sd):return ['%s: '%d.split(' ',1)[1]+' '.join(w if (w not in key or w in sd) else key[w] for w in s) for d,s in S]
unk=sum(c[w] for w in key if w not in seed)
print('control ads',len(S),'words',N,'still coded %.2f'%(unk/N),'seeds',seed)
json.dump(dict(key=key,seed=sorted(seed),count={w:c[w] for w in key}),open(B+'/key/control_key.json','w',encoding='utf-8'),ensure_ascii=False)
v=V(A);n=sum(len(l.split(': ',1)[1].split()) for l in v);u=sum(w.isupper() and len(w)>2 for l in v for w in l.split(': ',1)[1].split());print('V words',n,'coded %.2f'%(u/n))
for r,K in(('r1',A),('r2',A),('r3',STRICT)):
    open(f'{B}/{r}/set1.txt','w',encoding='utf-8').write('\n'.join(V(K)));open(f'{B}/{r}/set2.txt','w',encoding='utf-8').write('\n'.join(ctl(seed)))
