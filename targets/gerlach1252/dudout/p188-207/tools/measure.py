"""MESURE UNIQUE gerlach1252 pp.202-207 (lot Q3, portion réservée). Refuse de tourner deux fois."""
import sys,os,glob,gzip,json,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gtools import *
W=sys.argv[1]; B=sys.argv[2]; out=W+'/mesure/MEASURE-Q3.txt'
if os.path.exists(out): sys.exit('mesure déjà faite : '+out)
EXP={'key':'b47062382f6c2a5139eae147385ec92e1a02d869e2eeafe1f0a711e29d668555',
     'q3':'874e1f5173892644a8b06389758edef67b2a064892d1037f28ad784135ed7728'}
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
assert h(W+'/key_v2_frozen.tsv')==EXP['key'], 'clé modifiée'
assert h(B+'/Q3/BLIND.tsv')==EXP['q3'], 'Q3 modifié'
key=load_key(W+'/key_v2_frozen.tsv')
lex=build_lexicon(sorted(glob.glob(W+'/lexique/src/*reading*')))
la=json.load(gzip.open(W+'/lexique/src/lex_la.json.gz'))
lex|={norm(w) for w,f in la.items() if f>=2 and norm(w)}
sc=Scorer(lex)
rows=load_blind(B+'/Q3/BLIND.tsv')
ws=words(rows,key); S,n,t=sc.S(ws)
wit=sorted(sc.S(words(rows,k))[0] for k in witnesses(key,200,20261202))
ok = S>=0.85 and S>=wit[-1]+0.30
L=[f'lexique {len(lex)} mots ; mots valués {n} ; lettres {t} ; mots exclus {ws.count(None)}',
   f'S = {S:.4f}', f'témoins 200 (graine 20261202) : max {wit[-1]:.4f} moyenne {sum(wit)/len(wit):.4f}',
   f'marge S - max = {S-wit[-1]:+.4f}', 'VERDICT : '+('PASS' if ok else 'FAIL')]
for pg in sorted(set(r['page'] for r in rows)):
    L.append(f'  p.{pg} S={sc.S(words([r for r in rows if r["page"]==pg],key))[0]:.4f} (rapporté, non décisif)')
ex=sum(1 for w in ws if w and sc.dist(w)==0)
L.append(f'accord en mots (mot exact attesté) : {ex}/{n} = {ex/n:.4f} (rapporté, non décisif)')
open(out,'w').write('\n'.join(L)+'\n'); print('\n'.join(L))
