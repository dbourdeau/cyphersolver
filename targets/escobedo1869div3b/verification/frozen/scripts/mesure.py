# usage: mesure.py DOSSIER copieA copieB sortie_prefixe
import sys; sys.path.insert(0,sys.argv[1]+'/scripts'); from lib import *
import csv,difflib,collections
D,fa,fb,out=sys.argv[1:5]
DOUBLES={'v3_p327','v3_p328'}   # secondes photographies de v3_p326 et v3_p325
def lire(f):
    P=collections.OrderedDict()
    for r in csv.DictReader(open(f,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        pg=r['page'].strip(); L=P.setdefault(pg,[])
        toks=[t for t in r['nombres'].split() if t!='/']
        L.append(dict(l=int(re.match(r'\d+',r['ligne']).group()),av=(r['clair_avant'] or '').strip(),ap=(r['clair_apres'] or '').strip(),t=toks))
    return P
def base(t):
    m=re.match(r'(\d\d)(?!\d)',t); return m.group(1) if m else '#'
A,B=lire(fa),lire(fb); k=key(D+'/ref/key.tsv'); L=lex(D+'/ref/es.json.gz',3,4)
res={}; acc=open(out+'_accord.tsv','w'); acc.write('page\tA\tB\tegaux\taccord\tdetail\n')
tot=[0,0]; cons=open(out+'_consensus.tsv','w'); cons.write('page\tligne\tclair_avant\tnombres\tclair_apres\n')
for pg in sorted(A):
    sa=[(i,j,t) for i,s in enumerate(A[pg]) for j,t in enumerate(s['t'])]; a=[base(x[2]) for x in sa]
    b=[base(t) for s in B.get(pg,[]) for t in s['t']]
    c=['#']*len(a); det=[]; eg=0
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op=='equal':
            for x in range(i1,i2): c[x]=a[x]; eg+=a[x]!='#'
        else: det.append('l.%s A=%s B=%s'%(A[pg][sa[min(i1,len(sa)-1)][0]]['l'],' '.join(a[i1:i2]),' '.join(b[j1:j2])))
    n=max(len(a),len(b)); acc.write('%s\t%d\t%d\t%d\t%.4f\t%s\n'%(pg,len(a),len(b),eg,eg/n,' ; '.join(det)))
    if pg not in DOUBLES: tot[0]+=eg; tot[1]+=n
    # passages : on joint deux segments si aucun mot en clair ne les separe et si les lignes se suivent
    q=0; runs=[]; prev=None
    for s in A[pg]:
        r=c[q:q+len(s['t'])]; q+=len(s['t'])
        cons.write('%s\t%s\t%s\t%s\t%s\n'%(pg,s['l'],s['av'],' '.join(r),s['ap']))
        if prev and not prev['ap'] and not s['av'] and s['l']-prev['l']<=1: runs[-1]+=r
        else: runs.append(list(r))
        prev=s
    if pg not in DOUBLES: res[pg]=runs
acc.write('TOTAL\t\t%d\t%d\t%.4f\t\n'%(tot[1],tot[0],tot[0]/tot[1])); acc.close(); cons.close()
P=perms(k,200,20261230); m=open(out+'_mesure.tsv','w')
m.write('page\tnombres\tcle\tmeilleur_temoin\tmoyenne_temoins\tavance\tverdict\n')
def ligne(nom,runs):
    r=score(runs,k,L); t=[score(runs,p,L) for p in P]; v=r>=0.85 and r>=max(t)+0.30
    m.write('%s\t%d\t%.4f\t%.4f\t%.4f\t%+.4f\t%s\n'%(nom,sum(map(len,runs)),r,max(t),sum(t)/200,r-max(t),'PASSE' if v else 'NE PASSE PAS'))
ligne('ENSEMBLE',[r for x in res.values() for r in x])
for pg,r in res.items(): ligne(pg,r)
m.close()
