# v5: applies ADJUDICATED_CORRECTIONS_3Dec.tsv to the glossed scans as NEW *_v5 files, rebuilds the alignment (align_A_v5.txt)
# and a DRAFT key (key/key_v5_DRAFT.tsv). No freeze, no decode, no scoring. python3 -I scripts/build_v5.py
import re, collections, os
T='transcription/'
files={'240':'A_s240_heldout_v2.txt','243':'A_s243_heldout_v1.txt','253':'A_s253_v1.txt','254':'A_s254_v1.txt','258':'A_s258_v1.txt','259':'A_s259_v1.txt','267':'A_s267_v1.txt'}
strip=lambda x: re.sub(r'[a-z?]+$','',x)
# corrections: (scan,line,pos) -> (final or None=unsure)
corr={}; skipped=[]
tr={}; raw={}
for s,f in files.items():
    raw[s]=open(T+f,encoding='utf8').read().split('\n')
    for l in raw[s]:
        if l.startswith('#') or not l.strip(): continue
        p=l.split(); tr[(s,p[0])]=p[1:]
stats=collections.Counter()
for l in list(open(T+'ADJUDICATED_CORRECTIONS_3Dec.tsv'))[1:]:
    s,line,pos,ours,blind,verd,final,conf=l.rstrip('\n').split('\t'); s=s[1:]; pos=int(pos)
    cur=tr[(s,line)][pos-1]
    if strip(cur)!=strip(ours): skipped.append((s,line,pos,cur,ours,blind,verd,final)); stats['skipped_position_mismatch']+=1; continue
    stats[verd]+=1
    if verd=='unsure': corr[(s,line,pos)]=None
    elif verd in('blind','neither'): corr[(s,line,pos)]=strip(final)
    # ours: unchanged
# 219: own tick re-read (non-blind, not adjudicated): apply calls without '?'; '?' calls are excluded from key building
c219={}
for l in list(open(T+'CHANGES_3v5.tsv'))[1:]:
    f,line,pos,old,new,crop,conf,note=l.rstrip('\n').split('\t')
    if f!='A_s219_v5.txt': continue
    c219[('219',line,int(pos))]=None if new.endswith('?') else strip(new)
# new transcription files
for s,f in files.items():
    dst='A_s%s_v5.txt'%s
    out=['# v5 = %s with ADJUDICATED_CORRECTIONS_3Dec.tsv applied (blind/neither -> final; ours kept; unsure -> group marked ? and left out of key building). Not frozen.'%f]
    for l in raw[s]:
        if l.startswith('#') or not l.strip(): out.append(l); continue
        p=l.split()
        for i in range(1,len(p)):
            k=(s,p[0],i)
            if k in corr:
                suf=re.search(r'[a-z]+$',p[i]); suf=suf.group(0) if suf else ''
                p[i]=(strip(p[i])+suf+'?') if corr[k] is None else corr[k]+suf
        out.append(' '.join(p))
    assert not os.path.exists(T+dst) or os.environ.get('OVERWRITE_V5')=='1', dst
    open(T+dst,'w',encoding='utf8').write('\n'.join(out))
# alignment
allc=dict(corr); allc.update(c219)
out=['# align_A_v5.txt = align_A_v1 + v2_add + v3_add with groups corrected by position (ADJUDICATED_CORRECTIONS_3Dec.tsv for 240/243/253/254/258/259/267;',
     '# own non-blind tick re-read for 219, CHANGES_3v5.tsv). A group ending in ? is unsure and is left out of key building. 242 unchanged (no corrections listed).',
     '# Values and confidence letters are carried over unchanged from the earlier alignment; only the group numbers move. Not frozen.']
moves=collections.defaultdict(collections.Counter)  # old group -> new group counts
toks=[]
for fn in ['align_A_v1.txt','align_A_v2_add.txt','align_A_v3_add.txt']:
    for l in open(T+fn,encoding='utf8'):
        m=re.match(r'(\d+) (\S+) \| (.*)',l.rstrip('\n'))
        if not m:
            if l.startswith('##'): out.append(l.rstrip('\n'))
            continue
        scan,line=m.group(1),m.group(2); ts=[]
        for i,t in enumerate(m.group(3).split()):
            g,rest=t.split('=',1); k=(scan,line,i+1); ng=g
            if k in allc: ng=g+'?' if allc[k] is None else allc[k]
            moves[g][ng]+=1; ts.append(ng+'='+rest)
            val,conf=rest.rsplit('/',1); toks.append((ng,val,conf,scan,line,i+1))
        out.append('%s %s | %s'%(scan,line,' '.join(ts)))
open(T+'align_A_v5.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
# key (two-context rule, as v4)
subs=set()
for l in open(T+'subscripts_v2.tsv'):
    if l.startswith('#') or l.startswith('scan'): continue
    s,line,pos,g,m,*_=l.rstrip('\n').split('\t'); subs.add((s,line,int(pos)))
obs=collections.defaultdict(list); excl=0
for g,val,conf,scan,line,i in toks:
    if g.endswith('?'): excl+=1; continue
    sub=(scan,line,i) in subs
    obs[g].append((val,conf,'%s:%s/%d'%(scan,line,i)+('[sub]' if sub else '')+('[219 own re-read]' if scan=='219' else ''),sub))
def norm(v): return v.lower().replace('-','').replace('_',' ')
rank={'S':3,'P':2,'T':1,'X':0,'N':0}
rows=[]
for g,L in obs.items():
    good=[x for x in L if x[0]!='?' and x[1] in 'SPT']
    full=[x for x in good if not x[3]] or good
    ev=' ; '.join('%s[%s/%s]'%(e,v,c) for v,c,e,s in L)
    if not full: rows.append((g,'?','N',len(L),'','own',ev)); continue
    cnt=collections.Counter(norm(x[0]) for x in full)
    best=max(cnt,key=lambda k:(cnt[k],max(rank[x[1]] for x in full if norm(x[0])==k)))
    agree=[x for x in full if norm(x[0])==best]
    others=sorted(set(norm(x[0]) for x in good if norm(x[0])!=best))
    conf=max(agree,key=lambda x:rank[x[1]])[1]
    conf=('S' if conf=='S' else 'P') if len(agree)>=2 else 'T'
    rows.append((g,agree[0][0],conf,len(L),'|'.join(others),'own',ev))
rows.sort(key=lambda r:int(r[0]))
with open('key/key_v5_DRAFT.tsv','w',encoding='utf8') as f:
    f.write('# DRAFT, NOT FROZEN. Later-1789 code key v5: v4 sources with adjudicated transcription corrections of 3 Dec 2026 applied by position; two-context rule: S/P need >=2 agreeing contexts, one context = T.\n')
    f.write('# source: own = recovered from the decipherments of the time in ZbPop 423 (adjacent plaintext); cabinet 0; ciphertext-only 0. 219 tokens use a non-blind, unadjudicated tick re-read.\n')
    f.write('code\tvalue\tstatus\tn_seen\tother_values\tsource\tevidence\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
c=collections.Counter(r[2] for r in rows)
split=[(g,dict(m)) for g,m in moves.items() if len(m)>1]
renamed=[(g,dict(m)) for g,m in moves.items() if len(m)==1 and g not in m]
newcodes=set(obs); oldcodes=set(moves)
print('corrections',dict(stats)); print('skipped',skipped)
print('219 own changes applied',sum(v is not None for v in c219.values()),'excluded(?)',sum(v is None for v in c219.values()))
print('tokens',len(toks),'excluded unsure',excl,'types',len(rows),dict(c))
print('old codes',len(oldcodes),'split',len(split),'renamed whole',len(renamed))
print('new codes not in old set',len([g for g in newcodes if g not in oldcodes]), 'merged into existing code',len(set(n for g,m in moves.items() for n in m if n!=g and not n.endswith('?') and n in oldcodes)))
open('key/key_v5_DRAFT_moves.tsv','w').write('old_code\tnew_codes(count)\tkind\n'+'\n'.join('%s\t%s\t%s'%(g,' '.join('%s(%d)'%kv for kv in m.items()),k) for k,L in (('split',split),('renamed',renamed)) for g,m in sorted(L,key=lambda x:int(x[0])))+'\n')
conflicts=[r for r in rows if r[4]]
print('codes with conflicting values',len(conflicts))
