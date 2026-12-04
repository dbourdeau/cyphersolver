# Key v2 = v1 sources + align_A_v2_add.txt; subscript-marked tokens are recorded but do not decide the full value. python3 -I
import re, collections
subs=set()
for l in open('transcription/subscripts_v2.tsv'):
    if l.startswith('#') or l.startswith('scan'): continue
    s,line,pos,g,m,*_=l.rstrip('\n').split('\t'); subs.add((s,line,int(pos)))
obs=collections.defaultdict(list)
for fn in ['transcription/align_A_v1.txt','transcription/align_A_v2_add.txt','transcription/align_A_v3_add.txt']:
    for l in open(fn,encoding='utf8'):
        m=re.match(r'(\d+) (\S+) \| (.*)',l)
        if not m: continue
        scan,line=m.group(1),m.group(2)
        for i,t in enumerate(m.group(3).split()):
            g,rest=t.split('=',1); val,conf=rest.rsplit('/',1)
            sub=(scan,line,i+1) in subs
            obs[g].append((val,conf,f'{scan}:{line}/{i+1}'+('[sub]' if sub else ''),sub))
def norm(v): return v.lower().replace('-','').replace('_',' ')
rank={'S':3,'P':2,'T':1,'X':0,'N':0}
rows=[]
for g,L in obs.items():
    good=[x for x in L if x[0]!='?' and x[1] in 'SPT']
    full=[x for x in good if not x[3]] or good
    if not full:
        rows.append((g,'?','N',len(L),'','own',' ; '.join(f'{e}[{v}/{c}]' for v,c,e,s in L))); continue
    cnt=collections.Counter(norm(x[0]) for x in full)
    best=max(cnt,key=lambda k:(cnt[k],max(rank[x[1]] for x in full if norm(x[0])==k)))
    agree=[x for x in full if norm(x[0])==best]
    others=sorted(set(norm(x[0]) for x in good if norm(x[0])!=best))
    conf=max(agree,key=lambda x:rank[x[1]])[1]
    if len(agree)>=2: conf='S' if conf=='S' else 'P'
    else: conf='T'
    rows.append((g,agree[0][0],conf,len(L),'|'.join(others),'own',' ; '.join(f'{e}[{v}/{c}]' for v,c,e,s in L)))
rows.sort(key=lambda r:int(r[0]))
with open('key/key_v4.tsv','w') as f:
    f.write('# System A (later-1789 code) key v4: same sources as v3 (no new glossed page found); status rule: S/P need >=2 agreeing contexts, one context = T; deletion-mark tokens flagged [sub].\n')
    f.write('# source: own = recovered from the decipherments of the time in ZbPop 423; cabinet = from ZbPop 445-454 (none).\n')
    f.write('code\tvalue\tstatus\tn_seen\tother_values\tsource\tevidence\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
c=collections.Counter(r[2] for r in rows)
print('types',len(rows),'tokens',sum(len(L) for L in obs.values()),dict(c))
