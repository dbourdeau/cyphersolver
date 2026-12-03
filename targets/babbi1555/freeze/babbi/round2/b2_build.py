"""Round-2 table: round-1 votes (445 cc. 368/367) plus votes from aligning 444 c. 127 to my reading of slip 444 c. 126.
127 is segmented with the round-1 table (babbi_lib.decode_items); keys aligned to slip units by the token-letter DP of
nucci/scripts/nucci_em.py, hard EM 6 rounds starting from the round-1 table. Keys new in round 2 need >= 2 votes."""
import os,sys,json,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b2_lib import *
t1=json.load(open(os.path.join(BR,'table_frozen.json')))
T1=t1['table']; V1=t1['votes']
keys=page_keys('S_444_127',T1); P=units(os.path.join(BR,'slip_444_126_reading.txt'))
E={(v,k):0.5 for k,v in T1.items()}
for it in range(6):
    s,pairs=M.align(P,keys,E); E,c=M.estimate(pairs)

s,pairs=M.align(P,keys,E)
votes=collections.defaultdict(collections.Counter)
for k,d in V1.items():
    for v,n in d.items(): votes[k][v]+=n
v2=collections.defaultdict(collections.Counter)
for p,k,_,_ in pairs:
    if p and k: v2[k][p]+=1; votes[k][p]+=1
table={}
for k,c in votes.items():
    v,n=c.most_common(1)[0]
    if k in T1 or n>=2: table[k]=v
with open(os.path.join(H,'align_444_127.txt'),'w') as f:
    f.write('# key=unit alignment of 444 c. 127 (settled S) to slip 444 c. 126 (my reading), final round; _ = gap. Claude Opus 5.5, 28 Nov 2026.\n')
    f.write(' '.join(f'{k or "_"}={p or "_"}' for p,k,_,_ in pairs)+'\n')
json.dump({'table':table,'votes':{k:dict(c) for k,c in votes.items()},'votes_127':{k:dict(c) for k,c in v2.items()}},
          open(os.path.join(H,'table_round2.json'),'w'),indent=1,sort_keys=True)
ch=[(k,T1.get(k),table[k]) for k in sorted(table) if T1.get(k)!=table[k]]
print('round-1 symbols',len(T1),'round-2 symbols',len(table)); print('new or changed:',ch)
