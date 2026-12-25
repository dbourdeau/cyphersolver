import sys,os,random
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from common import *
lm=LM(corpus(sys.argv[1:])); R=parse(D+'/transcription.txt')
K={l.split('\t')[0]:norm(l.split('\t')[1]) for l in open(D+'/key.tsv',encoding='utf8').readlines()[1:]}
rs=runs(R,HELD,False); num=[t for r in rs for t in r if t.isdigit()]
s=lm.score(dec(rs,K)); print('reserve: %d signes, %d sans valeur %s ; score %.4f'%(len(num),sum(t not in K for t in num),sorted({t for t in num if t not in K}),s))
random.seed(4943); V=[k for k in K if K[k] in 'aeiou']; Co=[k for k in K if k not in V]
def perm(gs):
    d={}
    for g in gs:
        v=[K[k] for k in g]; random.shuffle(v); d.update(zip(g,v))
    return d
for n,gs in (('a libre',[list(K)]),('b par classe',[V,Co])):
    w=[lm.score(dec(rs,perm(gs))) for _ in range(2000)]; print('temoins',n,'max %.4f moy %.4f rang %d/2001'%(max(w),sum(w)/2000,1+sum(x>=s for x in w)))
print('texte corpus (repere) %.4f'%lm.score([corpus(sys.argv[1:2])[50000:60000]]))
KU={l.split('\t')[0]:l.split('\t')[1] for l in open(D+'/key.tsv',encoding='utf8').readlines()[1:]}
with open(D+'/decode.txt','w',encoding='utf8') as f:
    for k in LEARN+HELD:
        o='';p=''
        for t in R[k]:
            if t=='/': o+=' '
            elif is_code(t): o+='{'+t+'}'
            elif t.isdigit(): o+=KU.get(t,'<'+t+'>')
            else: o+=t
        f.write(k+(' R ' if k in HELD else ' A ')+o+'\n')
