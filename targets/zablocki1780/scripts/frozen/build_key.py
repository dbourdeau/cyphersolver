# Build key/key_v1.tsv and per-scan transcriptions from transcription/align_A_v1.txt. Run with python3 -I.
import re, collections
obs=collections.defaultdict(list); trans=collections.defaultdict(list)
for l in open('transcription/align_A_v1.txt',encoding='utf8'):
    m=re.match(r'(\d+) (\S+) \| (.*)',l)
    if not m: continue
    scan,line=m.group(1),m.group(2); gs=[]
    for i,t in enumerate(m.group(3).split()):
        g,rest=t.split('=',1); val,conf=rest.rsplit('/',1)
        gs.append(g); obs[g].append((val,conf,f'{scan}:{line}/{i+1}'))
    trans[scan].append((line,gs))
def norm(v): return v.lower().replace('-','').replace('_',' ')
rank={'S':3,'P':2,'T':1,'X':0,'N':0}
rows=[]
for g,L in obs.items():
    good=[(v,c,e) for v,c,e in L if v!='?' and c in 'SPT']
    if not good:
        rows.append((g,'?','N',len(L),'',' ; '.join(f'{e}[{v}/{c}]' for v,c,e in L))); continue
    cnt=collections.Counter(norm(v) for v,c,e in good)
    best=max(cnt, key=lambda k:(cnt[k], max(rank[c] for v,c,e in good if norm(v)==k)))
    agree=[x for x in good if norm(x[0])==best]
    others=sorted(set(norm(v) for v,c,e in L if v!='?' and norm(v)!=best))
    conf=max(agree,key=lambda x:rank[x[1]])[1]
    if len(agree)>=2 and conf=='T': conf='P'
    if others and conf=='S' and len(agree)<2: conf='P'
    shown=agree[0][0]
    rows.append((g,shown,conf,len(L),'|'.join(others),' ; '.join(f'{e}[{v}/{c}]' for v,c,e in L)))
rows.sort(key=lambda r:int(r[0]))
with open('key/key_v1.tsv','w') as f:
    f.write('# System A key v1, built only from the decipherment of the time on ZbPop 423 scans 253, 254, 258, 259, 267.\n')
    f.write('# status: S strong, P probable, T tentative, N no value. other_values = other readings seen for the same group.\n')
    f.write('code\tvalue\tstatus\tn_seen\tother_values\tevidence(scan:line/pos[gloss/conf])\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
for scan,ls in trans.items():
    with open(f'transcription/A_s{scan}_v1.txt','w') as f:
        f.write(f'# ZbPop 423 scan {scan}, System A cipher groups as read (one reader). Lines as in align_A_v1.txt.\n')
        for line,gs in ls: f.write(line+' '+' '.join(gs)+'\n')
c=collections.Counter(r[2] for r in rows)
tok=sum(len(L) for L in obs.values())
print('types',len(rows),'tokens',tok,dict(c))
