# construit cle-lettres.tsv depuis les blocs et la transcription de travail, puis applique la clé au lot de travail
import re
blk=[(20,22,'f'),(23,25,'m'),(26,28,'s'),(29,33,'z'),(34,35,'y'),(36,38,'r'),(39,41,'l'),(42,45,'e'),(46,48,'d'),(49,51,'k'),(52,54,'q'),(55,57,'x'),(61,63,'p'),(64,67,'i'),(68,70,'c'),(71,73,'b'),(74,76,'h'),(77,80,'o'),(81,84,'u'),(85,87,'t'),(88,90,'n'),(91,93,'g'),(94,97,'a')]
t=re.sub(r'\n@v0451 f\.222\n','',open('transcription-travail.txt').read())
G=[[int(x) for x in m.split('.') if x] for m in re.findall(r'\{([\d.]+)\}',t)]
G=[g for g in G if g]
seen={x for g in G for x in g if x<100}
with open('cle-lettres.tsv','w') as o:
    o.write("# nombre\tlettre\tstatut (vu = present dans le lot de travail ; bloc = seulement deduit du bloc)\n")
    for n in range(1,20):o.write(f"{n}\t-\t{'vu' if n in seen else 'bloc'}\n")
    for a,b,l in blk:
        for n in range(a,b+1):o.write(f"{n}\t{l}\t{'vu' if n in seen else 'bloc'}\n")
K={int(x.split('\t')[0]):x.split('\t')[1] for x in open('cle-lettres.tsv') if x[0]!='#'}
print('hors cle',seen-set(K),'types vus',len(seen))
L=[g for g in G if g[0]<100]
for g in L:print('.'.join(map(str,g)),''.join(K.get(x,'?') for x in g))
C=sorted({x for g in G for x in g if x>=100})
print('series',len(L),'nombres',sum(map(len,L)),'codes',sum(1 for g in G if g[0]>=100),'types',len(C));print(C)
