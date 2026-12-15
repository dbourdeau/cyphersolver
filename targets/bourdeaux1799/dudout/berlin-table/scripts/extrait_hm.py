import sys
# extrait_hm.py TABLE-BERLIN.tsv > TABLE-BERLIN-HM.tsv   (PREREG-BERLIN) : garde les lignes de classe HIGH ou MED, colonnes code, valeur, classe
r=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8') if not l.startswith('#')]
h=r[0]; ic,iv,ik=h.index('code'),h.index('valeur'),h.index('classe')
print('code\tvaleur\tclasse')
for q in r[1:]:
    if len(q)>ik and q[ik] in ('HIGH','MED') and q[iv]: print('%s\t%s\t%s'%(q[ic],q[iv],q[ik]))
