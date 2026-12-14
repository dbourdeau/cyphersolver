# usage: apply.py BASE_MESURE.tsv CHANGEMENTS.tsv OUT.tsv [EXCLU]
# règle fixée avant Fable : changement retenu si appuyé par >= 2 dépêches distinctes (hors EXCLU si donné)
import sys,re
base,chg,out=sys.argv[1:4]; ex=sys.argv[4] if len(sys.argv)>4 else None
T={}
for l in open(base,encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]!='code' and len(p)>1: T[p[0]]=p[1]
n=0; nk=0
for l in open(chg,encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='code' or len(p)<5: continue
    code,old,new,act,att=[x.strip() for x in p[:5]]
    units={u.split(':')[0] for u in att.split() if ':' in u}
    units.discard(ex)
    n+=1
    if len(units)<2: continue
    if act=='retirer': T.pop(code,None)
    elif act in('corriger','promouvoir') and new: T[code]=new
    else: continue
    nk+=1
with open(out,'w',encoding='utf-8') as f:
    f.write('code\tvaleur\n')
    for c,v in T.items(): f.write(f'{c}\t{v}\n')
print(f'changements={n} retenus={nk} table={len(T)}',file=sys.stderr)
