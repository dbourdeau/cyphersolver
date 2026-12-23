import re,random,math,csv,collections,difflib,sys
C='/Users/bdudout/Documents/cypher/'; H=C+'dechiffrements-europe/na-1675-1693/'; T=C+'_shared/cyphersolver/targets/chateauneuf1691/'
import unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae'))
    return re.sub('[^a-z]','',s).replace('v','u').replace('j','i').replace('y','i')
txt=norm(open(C+'dechiffrements-europe/cambrai-luxembourg-1710/test-villars1710/corpus_fr_1700_rakoczi.txt',encoding='utf-8',errors='ignore').read())
u=collections.Counter(txt);b=collections.Counter(zip(txt,txt[1:]));t=collections.Counter(zip(txt,txt[1:],txt[2:]));N=len(txt)
def lp(l,c):
    pu=u[c]/N; pb=(b[l[-1],c]+20*pu)/(u[l[-1]]+20)
    if len(l)<2: return math.log(pb/pu)
    return math.log((t[l[-2],l[-1],c]+20*pb)/(b[l[-2],l[-1]]+20)/pu)
memo={}
def j(x,y):
    k=(x[-2:],y[0])
    if k not in memo: memo[k]=lp(*k)
    return memo[k]
def pairs(seq,key): return [(p,q) for p,q in zip(seq,seq[1:]) if p in key and q in key]
def test(seq,key,n,rng):
    P=pairs(seq,key)
    if not P: return 0,0,0,0,1
    s=lambda k:sum(j(k[p],k[q]) for p,q in P)/len(P)
    S=s(key);ks=list(key);vs=[key[k] for k in ks];ge=0;tot=[]
    for _ in range(n):
        rng.shuffle(vs);x=s(dict(zip(ks,vs)));tot.append(x);ge+=x>=S-1e-12
    return len(P),S,sum(tot)/n,max(tot),(1+ge)/(n+1)
def rd(f):
    o=collections.OrderedDict()
    for l in open(H+f,encoding='utf-8'):
        m=re.match(r'\s*([GD]\d+)\s*:\s*(.*)',l)
        if m:o[m[1]]=[x.rstrip('?') if x!='|' else x for x in re.findall(r'\||#+|\d+\??',m[2])]
    return o
def main():
    A,B=rd('lecteur-A.txt'),rd('lecteur-B.txt')
    if list(A)!=list(B): print('ATTENTION étiquettes de lignes différentes')
    seq=[];tot=ag=0;dif=[]
    for k in A:
        a,bb=A[k],B.get(k,[])
        for op,i,i2,q,q2 in difflib.SequenceMatcher(None,a,bb,False).get_opcodes():
            if op=='equal': seq+=[x if x.isdigit() else None for x in a[i:i2]]
            else: seq+=[None]*max(i2-i,1); dif.append((k,a[i:i2],bb[q:q2]))
        tot+=sum(x!='|' for x in a)
    g=[x for x in seq if x]; print('groupes A',tot,'consensus',len(g),'codes distincts',len(set(g)),'max',max(map(int,g))); print('désaccords',dif)
    k91={r['code']:norm(r['value']) for r in csv.DictReader(open(T+'key.tsv',encoding='utf-8'),delimiter='\t') if r['status'].startswith('KEY_v') and norm(r['value'] or '')}
    k99={r['code']:norm(r['value']) for r in csv.DictReader(open(H+'cle-1699.tsv'),delimiter='\t')}
    own=[]
    for l in open(T+'transcription.txt',encoding='utf-8'):
        if re.match(r'\d{4}\|',l):
            for x in re.findall(r'\{[^}]*\}|\S+',l.split('|',3)[3]):
                m=re.match(r'(\d+)[?^]*$',x); own.append(m[1] if m else None)
        elif l.startswith('# LETTER'): own.append(None)
    rng=random.Random(1693)
    f='paires %d S %.3f témoins moy %.3f max %.3f p %.4f'
    print('contrôle K91 sur 1691 :',f%test(own,k91,9999,rng))
    for n,k in (('K91',k91),('K99',k99)): print(n,'sur 0247 : couverture %.3f'%(sum(x in k for x in g)/len(g)),f%test(seq,k,9999,rng))
    ok=0;np=[]
    for _ in range(50):
        c=rng.sample(sorted(k91),len(k99)); r=test(own,{x:k91[x] for x in c},999,rng); ok+=r[4]<=.005; np.append(r[0])
    print('puissance K91 réduite : %d/50, paires moy %.0f'%(ok,sum(np)/50))
main()
