# usage: measure.py key.tsv lexicon transcription [letter]; one line of groups per manuscript line, '|' clear text dropped
import sys,random,re
from lm import train,score,norm
key=dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[1]) if l[0]!='#')
f=train(sys.argv[2])
G=[]
for l in open(sys.argv[3]):
    if l[0]=='#' or not l.strip(): continue
    ref,_,b=l.partition(' ')
    if len(sys.argv)>4 and not ref.startswith(sys.argv[4]): continue
    b=re.sub(r'\{[^}]*\}',' | ',b)
    G+=[re.sub(r'[_^?]','',x) for x in b.split()]
def runs(k):
    o=[];c=''
    for g in G:
        v=k.get(g)
        if v is None or g=='|': o.append(c);c=''
        else: c+=norm(v)
    return o+[c]
cls=lambda g:'s' if not g[0].isdigit() or len(g)<3 else ('w' if ':' in g else 'u')
ks=list(key); R=random.Random(20261223); sh=[]
for _ in range(200):
    k={}
    for c in 'swu':
        a=[x for x in ks if cls(x)==c]; v=[key[x] for x in a]; R.shuffle(v); k.update(zip(a,v))
    sh.append(score(f,runs(k)))
n=[g for g in G if g!='|']; cov=sum(g in key for g in n)/len(n); s=score(f,runs(key))
print('groups',len(n),'coverage %.3f score %.3f shuffled mean %.3f best %.3f'%(cov,s,sum(sh)/200,max(sh)))
