"""POST HOC (après la mesure, NON décisif) : même S avec le lexique italien ajouté, et avec la seule substitution d'étiquettes SIG SEVEN->G."""
import sys,os,glob,gzip,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gtools import *
W=sys.argv[1]; B=sys.argv[2]
key=load_key(W+'/key_v2_frozen.tsv')
lex=build_lexicon(sorted(glob.glob(W+'/lexique/src/*reading*')))
for f in ['src/lex_la.json.gz','posthoc/lex_it.json.gz']:
    d=json.load(gzip.open(W+'/lexique/'+f)); lex|={norm(w) for w,c in d.items() if c>=2 and norm(w)}
sc=Scorer(lex); rows=load_blind(B+'/Q3/BLIND.tsv')
s=sc.S(words(rows,key))[0]; wit=max(sc.S(words(rows,k))[0] for k in witnesses(key,200,20261202))
print(f'+it : S={s:.4f} témoins max {wit:.4f}')
for r in rows: r['tokens']=r['tokens'].replace('SIG SEVEN','G')
s2=sc.S(words(rows,key))[0]; print(f'+it et SIG SEVEN->G : S={s2:.4f}')
