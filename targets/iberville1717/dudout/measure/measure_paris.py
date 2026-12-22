# measure_paris.py — UNE mesure sur les lignes tenues à l'écart (PROTOCOLE-PARIS.md § 5)
import json,random
B='/Users/bdudout/Documents/cypher/dechiffrements-europe/bl-add61574-1717/paris/'
D=json.load(open(B+'data-paris.json'));held=sorted(D['held']);L=D['L']
tab={l.split('\t')[0]:l.split('\t')[1] for l in open(B+'table-paris.tsv').read().splitlines()[1:]}
def key(i):
    f,p,l=i.split('-');return f,int(p[1:]),int(l[1:])
bypos={key(i):i for i in L}
def window(i):
    f,p,l=key(i);ws=set(L[i]['words'])
    for d in (-1,1):
        j=bypos.get((f,p,l+d))
        if j: ws|=set(L[j]['words'])
    return ws
WH={i:window(i) for i in held}
def score(t):
    ok=n=0
    for i in held:
        for v in L[i]['nums']:
            if v in t: n+=1; ok+= t[v] in WH[i]
    return ok,n
ok,n=score(tab); acc=ok/n if n else 0
vals=list(tab);words=[tab[v] for v in vals];ctrl=[]
for s in range(1,2001):
    r=random.Random(s);ww=words[:];r.shuffle(ww);o,m=score(dict(zip(vals,ww)));ctrl.append(o/m if m else 0)
c200=ctrl[:200]
print('lignes tenues a l ecart',len(held),'valeurs table',len(tab),'predictions n_eval',n,'justes',ok,'justesse %.4f'%acc)
print('200 temoins : max %.4f moyenne %.4f ; >= observe : %d/200'%(max(c200),sum(c200)/200,sum(1 for c in c200 if c>=acc)))
print('2000 temoins : max %.4f moyenne %.4f ; >= observe : %d/2000'%(max(ctrl),sum(ctrl)/2000,sum(1 for c in ctrl if c>=acc)))
if n>=30:
    succ=acc>=0.85 and acc>=max(c200)+0.30
    print('REGLE COMPLETE (n_eval>=30): justesse>=0.85 ET >= meilleur temoin + 0.30 :', 'SUCCES' if succ else 'ECHEC', '(seuil temoin %.4f)'%(max(c200)+0.30))
else:
    succ=sum(1 for c in ctrl if c>=acc)==0
    print('REGLE ALLEGEE (n_eval<30, textes courts) : 2000 cles melangees, aucune >= observe :', 'SATISFAITE (decode, non lu)' if succ else 'NON SATISFAITE', '; aucune lecture annoncee')
