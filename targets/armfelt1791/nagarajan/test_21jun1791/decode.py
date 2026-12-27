# Décodage de gel/CT-test.txt avec gel/KEY-v1.tsv (gelés). Aucune valeur n'est ajoutée ici.
# Sortie : pour chaque suite, chaque variante [x/y] : groupes → valeurs ; groupe absent de la clé = ‹code›.
import sys,json,re
sys.path.insert(0,__file__.rsplit('/',1)[0])
from segment import alts,seg
key={}
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    p=l.rstrip('\n').split('\t'); key[p[0]]=p[1]
tot=0;known=0
for l in open(sys.argv[2]):
    if l.startswith('#') or '|' not in l: continue
    pid,ctx,ct=[x.strip() for x in l.split('|')]
    outs=[]
    for v in alts(ct):
        g=seg(v)
        outs.append(' '.join(key.get(x,'‹%s›'%x) for x in g)+'   ['+' '.join(g)+']')
    g0=seg(alts(ct)[0]);tot+=len(g0);known+=sum(x in key for x in g0)
    print(pid,'|',ctx,'|',' || '.join(outs))
print('# groupes (1re variante):',tot,'connus:',known)
