# key v6.1 = build_v6.py with the pairs file replaced by transcription/align_v6_1_pairs.txt and the comparison made against key/key_v6.tsv (frozen). Same two-context rule, same code otherwise.
# ZbPop 14 cipher against ZbPop 373 clear copies). Writes key/key_v6_1_preaudit.tsv and key/key_v6_1_report.txt. No decode, no scoring. Run: python3 -I scripts/build_v6.py
# Two-context rule: S or P needs >=2 contexts with the same normalised value (S if one of them is an S alignment, else P); one context, or no agreement, = T (tentative).
# Left out: tokens marked X or N, groups ending in '?', value '?'. A group with a small letter under it (2770a) is its own code in the pairs;
# in the v5 pages subscripts are flagged [sub] from subscripts_v2.tsv and, as in v5, used only when a code has no unflagged context.
import re, collections, unicodedata, os
T='transcription/'
def norm(v):
    v=unicodedata.normalize('NFD',v.lower()); v=''.join(c for c in v if unicodedata.category(c)!='Mn')
    return v.replace('-','').replace('_',' ').strip()
subs=set()
for l in open(T+'subscripts_v2.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('scan'): continue
    s,line,pos,*_=l.rstrip('\n').split('\t'); subs.add((s,line,int(pos)))
obs=collections.defaultdict(list); stats=collections.Counter()
def read(fn,src):
    for l in open(T+fn,encoding='utf8'):
        m=re.match(r'(\d+) (\S+) \| (.*)',l.rstrip('\n'))
        if not m: continue
        for i,t in enumerate(m.group(3).split()):
            g,rest=t.split('=',1); val,conf=rest.rsplit('/',1); und=g.startswith('~'); g=g.lstrip('~'); stats[src+' tokens']+=1
            if g.endswith('?'): stats[src+' unsure group left out']+=1; continue
            if src=='v5': ev='423s%s:%s/%d'%(m.group(1),m.group(2),i+1); sub=(m.group(1),m.group(2),i+1) in subs; ev+='[sub]' if sub else ''
            else: ev='No%s:%s/%d'%(m.group(1),m.group(2),i+1)+('[underlined]' if und else ''); sub=False
            if conf in 'XN' or val=='?': stats[src+' '+conf+' left out']+=1
            obs[g].append((val,conf,ev,sub,src))
read('align_A_v5.txt','v5'); read('align_v6_1_pairs.txt','pairs')
rank={'S':3,'P':2,'T':1}
rows=[]
for g,L in obs.items():
    good=[x for x in L if x[0]!='?' and x[1] in 'SPT']
    full=[x for x in good if not x[3]] or good
    ev=' ; '.join('%s[%s/%s]'%(e,v,c) for v,c,e,s,src in L)
    srcs='+'.join(sorted(set(x[4] for x in L)))
    if not full: rows.append([g,'?','N',len(L),'','own',srcs,ev]); continue
    cnt=collections.Counter(norm(x[0]) for x in full)
    best=max(cnt,key=lambda k:(cnt[k],max(rank[x[1]] for x in full if norm(x[0])==k),sum(x[4]=='pairs' for x in full if norm(x[0])==k)))
    agree=[x for x in full if norm(x[0])==best]
    others=sorted(set(norm(x[0]) for x in good if norm(x[0])!=best))
    top=max(agree,key=lambda x:rank[x[1]])[1]
    st=('S' if top=='S' else 'P') if len(agree)>=2 else 'T'
    rows.append([g,agree[0][0],st,len(L),'|'.join(others),'own',srcs,ev])
key=lambda r:(int(re.match(r'\d+',r[0]).group()),r[0])
rows.sort(key=key)
assert not os.path.exists('key/key_v6_1_preaudit.tsv') or os.environ.get('OVERWRITE_V6_1')=='1'
with open('key/key_v6_1_preaudit.tsv','w',encoding='utf8') as f:
    f.write('# Key v6.1, later-1789 Zablocki code (Berlin despatches 1789-1791). Built by scripts/build_v6_1.py from align_A_v5.txt (glossed pages, ZbPop 423) and align_v6_1_pairs.txt (ZbPop 14 against the clear copies in ZbPop 373).\n')
    f.write('# status: S strong, P probable (both need two or more agreeing contexts), T tentative (one context or no agreement), N seen but no value. source: own = our recovery from adjacent or parallel plaintext of the time; cabinet 0; ciphertext-only 0.\n')
    f.write('# Read by AI tools (one AI reader for the pairs); no person has checked each group by hand.\n')
    f.write('code\tvalue\tstatus\tn_seen\tother_values\tsource\tseen_in\tevidence\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
# report
k5={}
for l in open('key/key_v6.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>3 and p[0][:1].isdigit(): k5[p[0]]=(p[1],p[2])
c=collections.Counter(r[2] for r in rows); R=[]
R.append('key v6.1 build report'); R.append('token counts: '+', '.join('%s=%d'%kv for kv in sorted(stats.items())))
R.append('codes (types) %d: S %d, P %d, T %d, N %d'%(len(rows),c['S'],c['P'],c['T'],c['N']))
R.append('codes by where seen: '+', '.join('%s=%d'%kv for kv in sorted(collections.Counter(r[6] for r in rows).items())))
k6={r[0]:r for r in rows}
changed=[(g,k5[g],(k6[g][1],k6[g][2])) for g in sorted(k5,key=lambda g:(int(re.match(r'\d+',g).group()),g)) if g in k6 and k5[g][0]!='?' and k6[g][1]!='?' and norm(k5[g][0])!=norm(k6[g][1])]
stat=[(g,k5[g][1],k6[g][2]) for g in k5 if g in k6 and k5[g][1]!=k6[g][2]]
up=sum(1 for g,a,b in stat if 'NTPS'.index(b)>'NTPS'.index(a)); down=len(stat)-up
R.append('v6 codes %d, all still present %s; new codes not in v6: %d (of which with a letter under the group: %d)'%(len(k5),all(g in k6 for g in k5),len([g for g in k6 if g not in k5]),len([g for g in k6 if g not in k5 and not g.isdigit()])))
R.append('values changed from v6 (normalised value differs): %d'%len(changed))
for g,a,b in changed: R.append('  %s\tv6 %s/%s\t-> v6.1 %s/%s\tother: %s'%(g,a[0],a[1],b[0],b[1],k6[g][4]))
R.append('status changed with the same or a new value: %d (raised %d, lowered %d)'%(len(stat),up,down))
base=collections.defaultdict(list)
for g in k6:
    if not g.isdigit(): base[re.match(r'\d+',g).group()].append(g)
split=[]
for b,vs in sorted(base.items(),key=lambda x:int(x[0])):
    for v in vs:
        if b in k6 and k6[b][1]!='?' and k6[v][1]!='?' and norm(k6[b][1])!=norm(k6[v][1]): split.append((b,k6[b][1],v,k6[v][1]))
R.append('codes with a letter under the group: %d; of these the bare number is also in the key for %d; codes split (bare number and lettered form carry different values): %d'%(sum(len(v) for v in base.values()),sum(1 for b in base if b in k6),len(split)))
for s in split: R.append('  %s=%s\t%s=%s'%s)
conf=[r for r in rows if r[4]]
R.append('codes with more than one value seen: %d'%len(conf))
open('key/key_v6_1_report.txt','w',encoding='utf8').write('\n'.join(R)+'\n'); print('\n'.join(R))
