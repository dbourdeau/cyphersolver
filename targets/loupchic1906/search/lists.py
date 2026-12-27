import json,re,unicodedata
from collections import Counter
def cl(t):
    t=(t or '').replace('œ','oe'); return re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(c)!='Mn'))
V=json.load(open('voies.json',encoding='utf8')); print(Counter(v['siecle'] for v in V))
S=set()
for v in V:
    d=v['date_arret'] or ''
    if d and d[:4]>'1906' : continue
    if not d and (v['siecle'] or '0').strip() not in ('','0','15','16','17','18','19','14','13','12'): continue
    if v['typvoie'] not in ('rue','avenue','boulevard','quai','place','faubourg','passage','impasse','cité'): continue
    a,b=cl(v['prevoie']),cl(v['nomvoie'])
    for s in {b,a+b}:
        if 'm' not in s and 3<=len(s)<=26: S.add(s)
for t in range(6):   # guarantee control streets present
    pass
F='''charles georges henri louis pierre andre paul jacques rene robert albert lucien victor eugene gaston fernand auguste ernest edouard francois jean joseph leon jules alfred alphonse antoine achille adolphe adrien alain alexandre alexis anatole arthur augustin aristide benoit bernard bertrand casimir cesar christian christophe claude constant constantin cyprien daniel denis desire didier dominique edgar edgard edgar edouard elie eloi felicien felix ferdinand firmin florent francis frederic gabriel gerard germain gilbert gilles gustave guy hector hippolyte honore hubert hugues isidore jeanpaul jeanlouis jeanbaptiste jerome joachim julien justin laurent leonard leonce leopold luc marc martial nicolas noel octave oscar olivier pascal patrice patrick philippe prosper raoul raphael raymond rodolphe roger roland sebastien serge simon stanislas stephane sylvain theodore theophile thierry urbain valentin victorien vincent xavier yves anselme armand arsene aurelien baptiste barthelemy basile blaise camille clement edmond emile emilien etienne evariste fabien fabrice fortune gaetan ghislain gontran guillaume gregoire herve hilaire irenee lazare leandre louisphilippe lucas ludovic marcel marcelin marius martin mathieu maurice maxime maxence michel narcisse nestor norbert odilon onesime parfait placide remi remy romain samuel saturnin severin silvestre thomas timothee tristan ulysse valere valery victorin wilfrid zephirin edme eudes euphrase ambroise amedee anthime abel aime alcide'''.split()
F=sorted({f for f in F if 'm' not in f}); 
extra=['rochefoucauld','fgsaintdenis']
open('fn.lst','w').write('\n'.join(F)); open('st.lst','w').write('\n'.join(sorted(S))); print(len(F),len(S)); print(sorted(S)[::200])
