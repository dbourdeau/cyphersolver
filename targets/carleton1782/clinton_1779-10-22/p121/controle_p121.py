# Contrôle a posteriori (NON préenregistré) : clé gelée key2_armylist.tsv sur la p. 121 (449 groupes), méthode de measure2.py.
import re,random,difflib,collections,os
HERE=os.path.dirname(os.path.abspath(__file__))
key={}
for l in open(os.path.join(HERE,'../test/frozen/key2_armylist.tsv')):
    if l.startswith('#'): continue
    k,v=l.split('\t')[:2]; key[k]=v
H=[]
for l in open(os.path.join(HERE,'decode_759.txt')):
    m=re.match(r'C\d (.*) => ',l)
    if m: H+=m.group(1).split()
cl=open(os.path.join(HERE,'../test/frozen/clair_epoque_p134-135.txt')).read().split('\n',2)[2]
a=cl.index('would with'); b=cl.index('having therefore')+len('having therefore')
ref=re.sub('[^a-z]','',cl[a:b].lower())
def score(k):
    dec=''.join(k.get(x,'?') for x in H)
    return sum(bl.size for bl in difflib.SequenceMatcher(None,dec,ref,autojunk=False).get_matching_blocks())/len(H)
s=score(key); byline=collections.defaultdict(list)
for k in key: byline[k.split('-')[0]].append(k)
best=0
for seed in range(1,201):
    r=random.Random(seed); K={}
    for ln,cells in byline.items():
        L=[key[c] for c in cells]; r.shuffle(L); K.update(zip(cells,L))
    best=max(best,score(K))
print('groupes',len(H),'ref lettres',len(ref),'accord %.3f meilleur temoin %.3f'%(s,best))
