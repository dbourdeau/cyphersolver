"""Round-3 build of the Nucci table (Claude Opus 5.5, 28 Nov 2026). Same method as round 2 (nucci/scripts/nucci_build.py):
hard-EM token-to-unit alignment (nucci_em.align), 10 rounds from the round-2 seed, majority vote per symbol, at least 2 votes.
Build pairs: 394 A c. 1150r / 1151r, c. 1152r / 1153r (round 2), and 395 c. 130r all 30 lines / 131r units 0-1016
(131r lines 1-19 up to 'ci uolere'; the split was fixed by scripts/r3_split.py with the round-2 table).
Nothing from 395 c. 130v or from 131r units 1017 onward is used. 413 c. 625v is not used.
Also writes, for every dot-above token, the plain text between its aligned neighbours (r3_dotsigns.txt), for settling word signs by hand."""
import sys,os,json,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import r3_lib as L
import nucci_em as M
SPLIT=1017
PAIRS=[('S_394A_1150r',L.slip_units('slip_394A_1151r_reading.txt')),('S_394A_1152r',L.slip_units('slip_394A_1153r_reading.txt')),
       ('S_395_130r_full',L.slip_units('slip_395_131r_reading_full.txt')[:SPLIT])]
SEED={('a','4'):1.0,('e','9'):1.0,('o','7'):1.0,('r','35'):1.0,('CHE','4^'):1.0}
data=[(P,[t for t in L.tokens(p) if '?' not in t],p) for p,P in PAIRS]
E=dict(SEED)
for it in range(10):
    allp=[]
    for P,T,_ in data: s,pairs=M.align(P,T,E); allp+=pairs
    E,c=M.estimate(allp)
votes=collections.defaultdict(collections.Counter); dots=[]
with open(os.path.join(L.R3,'r3_build_alignment.txt'),'w') as f:
    f.write('# token=unit alignment, final round (Claude Opus 5.5, 28 Nov 2026). _ = gap.\n')
    for P,T,p in data:
        s,pairs=M.align(P,T,E); f.write(f'## {p} cost {s:.0f}\n'+' '.join(f'{t or "_"}={q or "_"}' for q,t,_,_ in pairs)+'\n')
        for q,t,_,_ in pairs:
            if q and t: votes[t][q]+=1
        for k,(q,t,i,j) in enumerate(pairs):
            if t and '^' in t:
                # plain units between previous and next token that was matched
                a=k-1
                while a>=0 and not(pairs[a][0] and pairs[a][1]): a-=1
                b=k+1
                while b<len(pairs) and not(pairs[b][0] and pairs[b][1]): b+=1
                lo=pairs[a][3]+1 if a>=0 else 0; hi=pairs[b][3] if b<len(pairs) else len(P)
                ctx_l=''.join(u if len(u)==1 else '['+u+']' for u in P[max(0,lo-12):lo])
                win=''.join(u if len(u)==1 else '['+u+']' for u in P[lo:hi])
                ctx_r=''.join(u if len(u)==1 else '['+u+']' for u in P[hi:hi+12])
                ntl=' '.join(x[1] or '_' for x in pairs[max(0,k-3):k]); ntr=' '.join(x[1] or '_' for x in pairs[k+1:k+4])
                dots.append(f'{p}\t{t}\taligned={q}\t{ctx_l} <<{win}>> {ctx_r}\ttokens: {ntl} [{t}] {ntr}')
table={t:v.most_common(1)[0][0] for t,v in votes.items() if v.most_common(1)[0][1]>=2}
json.dump({'tokenising':'[138] + next figure = one symbol; other figures alone; dot above kept (x^)','table':table,
           'votes':{t:dict(v) for t,v in votes.items()}},open(os.path.join(L.R3,'table_r3_built.json'),'w'),indent=1,sort_keys=True)
open(os.path.join(L.R3,'r3_dotsigns.txt'),'w').write('# dot-above tokens in the build alignment: page, token, unit it aligned to, plain window between matched neighbours <<>>\n'+'\n'.join(dots)+'\n')
old=json.load(open(os.path.join(L.R2,'table_frozen.json')))['table']
for t in sorted(set(old)|set(table)):
    if old.get(t)!=table.get(t): print('change',t,old.get(t),'->',table.get(t),dict(votes[t]))
print('symbols',len(table))
