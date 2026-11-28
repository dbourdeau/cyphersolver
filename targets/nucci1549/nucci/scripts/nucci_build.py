"""Build the Nucci table from two cipher pages and their filed decipherments.
Tokenising rule: a figure 1, 3 or 8 opens a two-figure symbol; any other figure stands alone; a dot above makes a distinct symbol (4^, 6^).
Plain side: letters, with whole words che and per and the titles V.S. and S. Ex. as single units.
Alignment: token-to-letter dynamic programme with gaps (scripts/nucci_em.py), hard EM from a 4-symbol seed, 10 rounds,
then majority vote per symbol over both pages. Claude Opus 5.5, 28 Nov 2026. No language model is used."""
import sys,os,re,json,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import nucci_lib as N, nucci_em as M
R=N.ROOT
PAIRS=[('S_394A_1150r','slip_394A_1151r_reading.txt'),('S_394A_1152r','slip_394A_1153r_reading.txt')]
SEED={('a','4'):1.0,('e','9'):1.0,('o','7'):1.0,('r','35'):1.0,('CHE','4^'):1.0}
data=[(N.slip_units(s),[t for t in N.tokens(p) if '?' not in t],p) for p,s in PAIRS]
E=dict(SEED)
for it in range(10):
    allpairs=[]
    for P,T,_ in data:
        s,pairs=M.align(P,T,E); allpairs+=pairs
    E,c=M.estimate(allpairs)
votes=collections.defaultdict(collections.Counter)
with open(os.path.join(R,'build_alignment.txt'),'w') as f:
    f.write('# token=letter alignment, final round (Claude Opus 5.5, 28 Nov 2026). _ = gap.\n')
    for P,T,p in data:
        s,pairs=M.align(P,T,E); f.write(f'## {p} cost {s:.0f}\n')
        f.write(' '.join(f'{t or "_"}={q or "_"}' for q,t,_,_ in pairs)+'\n')
        for q,t,_,_ in pairs:
            if q and t: votes[t][q]+=1
table={t:v.most_common(1)[0][0] for t,v in votes.items() if v.most_common(1)[0][1]>=2}
json.dump({'tokenising':'[138] + next figure = one symbol; other figures alone; dot above kept (x^)','table':table,
           'votes':{t:dict(v) for t,v in votes.items()}},open(os.path.join(R,'table_frozen.json'),'w'),indent=1,sort_keys=True)
inv=collections.defaultdict(list)
for t,v in table.items(): inv[v].append(t)
for v in sorted(inv): print(v,' '.join(sorted(inv[v])))
for t in sorted(votes,key=lambda t:-sum(votes[t].values())): print(t,dict(votes[t].most_common(4)))
