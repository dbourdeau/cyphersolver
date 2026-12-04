"""Build a System-B key TSV from em_align Viterbi output. usage: build_key.py <align.tsv> <out.tsv>
Rules (fixed before any held-out page is transcribed):
 S: modal value seen >=3 times, in >=2 passages, modal share >=0.6
 P: modal value seen >=2 times, modal share >=0.5
 Alphabetical audit: in each code section (360-639, 640-779, 1050-1239, 2000-2199) the S/P values are put in code order;
 the longest non-decreasing run (I=J, U=V folded) is kept; S/P values off that run become T (audit column 'off').
 T: anything else with a non-empty modal value (one context, or no agreement)
 N: modal value empty (null/punctuation) -> value '' status N
 Codes 75 and 70 are recorded as punctuation candidates if their modal value is empty."""
import sys, collections
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])][1:]
per=collections.defaultdict(list)
for u,pos,t,v in rows: per[t].append((v,u))
out=['code\tvalue\tstatus\tn_seen\tn_modal\tn_units_modal\tother_values']
def key(t):
    b=t.split('_'); return (int(b[0].rstrip('?')), b[1] if len(b)>1 else '')
cnt=collections.Counter()
for t in sorted(per,key=key):
    c=collections.Counter(v for v,_ in per[t]); mv,mn=c.most_common(1)[0]; n=len(per[t])
    nu=len(set(u for v,u in per[t] if v==mv)); share=mn/n
    if mv=='': st='N'
    elif mn>=3 and nu>=2 and share>=0.6: st='S'
    elif mn>=2 and share>=0.5: st='P'
    else: st='T'
    cnt[st]+=1
    others=';'.join(f'{v}:{k}' for v,k in c.most_common() if v!=mv)
    out.append(f'{t}\t{mv}\t{st}\t{n}\t{mn}\t{nu}\t{others}')
# alphabetical audit
import re
SECT=[(360,639),(640,779),(1050,1239),(2000,2199)]
def fold(v): return v.replace('j','i').replace('v','u')
rowsk=[r.split('\t') for r in out[1:]]
for lo,hi in SECT:
    idx=[i for i,r in enumerate(rowsk) if r[2] in 'SP' and lo<=int(r[0].split('_')[0].rstrip('?'))<=hi]
    vals=[fold(rowsk[i][1]) for i in idx]
    n=len(vals); best=[1]*n; prev=[-1]*n
    for i in range(n):
        for j in range(i):
            if vals[j]<=vals[i] and best[j]+1>best[i]: best[i]=best[j]+1; prev[i]=j
    keep=set()
    if n:
        k=max(range(n),key=lambda i:best[i])
        while k!=-1: keep.add(idx[k]); k=prev[k]
    for i in idx:
        if i not in keep: cnt[rowsk[i][2]]-=1; rowsk[i][2]='T'; cnt['T']+=1; rowsk[i].append('off')
out=[out[0]+'\taudit']+['\t'.join(r+([''] if len(r)==7 else [])) for r in rowsk]
open(sys.argv[2],'w').write('\n'.join(out)+'\n'); print(dict(cnt), 'total', sum(cnt.values()))
