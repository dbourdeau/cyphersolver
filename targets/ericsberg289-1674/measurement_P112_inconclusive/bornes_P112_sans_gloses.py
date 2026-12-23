import sys,json
sys.path.insert(0,'.')
from lib import *
t=json.load(open('sortie/table_apprise.json'))
w,l=t['words'],t['letters']
ga=parse_nums_only('inputs/lecteurA_P112_nombres_sans_gloses.txt');gb=parse_nums_only('inputs/lecteurB_P112_nombres_sans_gloses.txt')
idx={(g['start'],tuple(g['nums'])):g for g in gb}
cand=[a for a in ga if nums_clean(a['nums']) and (a['start'],tuple(a['nums'])) in idx]
N=sum(len(a['nums']) for a in cand)
kn=sum(1 for a in cand for n in a['nums'] if n in w or n in l)
print('P112 groupes A',len(ga),'B',len(gb),'groupes a nombres nets identiques (meme rang):',len(cand),'nombres',N,'connus par la table',kn)
