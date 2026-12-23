"""Apprentissage : groupes ou les deux lecteurs s'accordent ; desaccord ou doute de l'un = '?' (ignore dans la cle). Clair du lecteur A."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from accord import lire,D
for v in '042 070 071 138 154 211 076 077 081 082 087 088 092 100 101 102 106 107 121 125'.split():
    a=lire('A',v);b=lire('B',v);assert len(a)==len(b)
    with open(f'{D}/pairs_2/v{v}.txt','w') as f:
        pg=''
        for (p,c,g),(p2,c2,h) in zip(a,b):
            assert len(g)==len(h),(v,g,h)
            if p!=pg:f.write('@'+p+'\n');pg=p
            f.write(c+' | '+' '.join(x if x==y else x.strip('?')+'?' for x,y in zip(g,h))+'\n')
