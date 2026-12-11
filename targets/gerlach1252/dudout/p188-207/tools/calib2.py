import sys,os,glob,gzip,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gtools import *
W=sys.argv[1]; B=sys.argv[2]; minf=int(sys.argv[3])
key=load_key(W+'/key_v2_frozen.tsv')
lex=build_lexicon(sorted(glob.glob(W+'/lexique/src/*reading*')))
la=json.load(gzip.open(W+'/lexique/src/lex_la.json.gz'))
lex|={norm(w) for w,f in la.items() if f>=minf and norm(w)}
print('minf',minf,'lexique',len(lex))
sc=Scorer(lex)
for q in ['Q1','Q2']:
    rows=load_blind(f'{B}/{q}/BLIND.tsv')
    print(q,' '.join(f"{pg}:{sc.S(words([r for r in rows if r['page']==pg],key))[0]:.3f}" for pg in sorted(set(r['page'] for r in rows))))
    ws=words(rows,key); s,n,t=sc.S(ws)
    wit=[sc.S(words(rows,k))[0] for k in witnesses(key,50,1)]
    print(q,'TOTAL',round(s,3),n,t,'temoins50 max',round(max(wit),3),'moy',round(sum(wit)/len(wit),3))
