import csv,re,collections
from mesure2 import n,P,R0
c=[t.rstrip('?') for l in open('cipher_arbitre.txt') if l[0]!='#' for t in l.split()[1:] if re.search(r'\d',t)][235:]
V="dat|hy Heer|Grave van Gronsvelt|wyders|deese|laatst|e|p|e|r|i|o|de|niet|sal hebben|te|vervatten|in|geschrifte|maar|deselve|alleen|m|o|n|de|l|i|n|g|ter|gelegentheid|sal|opgeeven|als|een|Consideratie|van|hem selve|wordende|aan|desselfs|kundigheid|en|h|a|b|i|l|i|t|e|i|t|geheel|overgelaaten|om|daar van|gebruik|te|maaken|of|niet|te|maaken|so als|hy|oordeelen|sal|het|convenabel|s|t|e|te|sullen|weesen".split('|')
assert len(V)==len(c)==77,(len(V),len(c))
t=n(' '.join(l for l in open('clear87.txt') if l[0]!='#')); assert n(''.join(V))==t
open('pairs87.tsv','x').write('groupe\tvaleur\n'+''.join(f'{a}\t{b}\n' for a,b in zip(c,V)))
d=collections.OrderedDict()
FIX={"'787":'op de',"'''464":'een'}
for _,g,v in P: d.setdefault(g,[]).append((FIX.get(g,v),'86'))
for g,v in zip(c,V): d.setdefault(g,[]).append((v,'87'))
N={"'787":'was "op" before scan 87; "de" moved here from \'\'\'464',"'''464":'"de een" before scan 87; scan 87 has "een"',"100":'o in "mogte"; the draft has u in "kunnen", so the cipher probably spells "konnen"',"=839":'"te" by position; ^837 to ^840 are "te" too, so the bar may be a slip',"434":'draft "dit alles" and "alles"; "dit" probably left out',"''253":'"hy Heer" or "hy"',"'''884|885":'last figure written over: 884 or 885; \'\'\'884 is "geheel"',"161":'161 or 162 at the second place',"'404":'split of "om het Comptoir" uncertain',"'395":'split of "Comptoir" uncertain',"113":'split of "ontfangen" uncertain',"=123":'split of "ontfangen" uncertain',"'''220":'split of "een decente" uncertain',"85":'split of "mondeling" uncertain'}
miss=[g for _,g,v in R0 if v=='?' or v[0]=='#']
rows=[]
for g,x in d.items():
    vs=list(dict.fromkeys(v for v,_ in x)); s=sorted({q for _,q in x}); best=min(vs,key=lambda t:len(n(t)))
    rows.append((g,best,len(x),'+'.join(s),N.get(g,'')))
rows.sort(key=lambda r:(re.match(r'\D*',r[0])[0],int(re.search(r'\d+',r[0])[0])))
with open('key_en.tsv','x') as f:
    f.write("# Values set against the draft: scan 86 left (cipher lines 1-20) and scan 87 right (cipher lines 20-26). ' '' ''' strokes, ^ caret, v caron, = bar, : two dots, ~ dash after the number\ngroup\tvalue\tplaces\tscans\tnote\n")
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
rep={g:x for g,x in d.items() if len(x)>1}
print(len(rows),'valeurs ; repetes',len(rep),'; plusieurs valeurs',{g:list(dict.fromkeys(v for v,_ in x)) for g,x in rep.items() if len({n(v) for v,_ in x})>1},'; sans valeur',miss)
old={g for _,g,v in P}; print('groupes 87 nouveaux',len({g for g in c if g not in old}),'; communs',sum(g in old for g in c),[ (g,b) for g,b in zip(c,V) if g in old and n(b) not in {n(v) for v,q in d[g] if q=='86'}])
