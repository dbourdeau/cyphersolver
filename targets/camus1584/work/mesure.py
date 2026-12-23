import random
K=dict(l.rstrip('\n').split('\t') for l in open('cle_tomokiyo_par_forme.tsv'))
T=[w.split() for l in open('transcription.txt') if l[0]!='#' for w in l.split('|')]
n=lambda s:s.replace(' ','').replace('v','u').replace('j','i').replace('y','i')
R=n(open('reference_marge.txt').read().strip())
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
sc=lambda k:1-lev(n(''.join(k[s] for w in T for s in w)),R)/len(R)
print(' '.join(''.join(K[s] for s in w) for w in T if w)); s=sc(K)
r=random.Random(1);c=[]
for _ in range(5000):
    v=list(K.values());r.shuffle(v);c.append(sc(dict(zip(K,v))))
print('signes',sum(map(len,T)),'ref',len(R),'score %.3f max temoin %.3f moy %.3f'%(s,max(c),sum(c)/5000))
