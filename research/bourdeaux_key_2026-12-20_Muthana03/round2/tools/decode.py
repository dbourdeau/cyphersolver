"""decode.py transcription.tsv out_prefix : apply Berlin key to an uncopied despatch."""
import sys,csv,collections,bisect
sys.path.insert(0,'.')
from common import norm,mark,load_key,T
K={r['code']:r for r in csv.DictReader(open('../report/berlin_key.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
if len(sys.argv)>3:  # held-out key from consolidate.py output
    MAP={'aligned-multi':'aligned (2+ witnesses)','aligned+1808':'aligned (agrees with 1808 table)','aligned-single':'aligned (1 witness)','conflict':'conflicting alignments','null?':'aligned to no clear word (null?)'}
    K={}
    for r in csv.DictReader(open(sys.argv[3],encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        r['class']=MAP.get(r['status'],r['status']); K[r['code']]=r
H=load_key(T+'bourdeaux1808/key.tsv')   # 1808 HIGH (validated on a held-out St Petersburg letter)
# bracketing anchors: word-initial values, strong classes, per mark section
anch=collections.defaultdict(list)
for c,r in K.items():
    if r['class'].startswith('aligned (2+') or 'agrees with 1808' in r['class']:
        v=r['value']
        if v.startswith('-'): continue
        n,mk=mark(c)
        if n is not None: anch[mk].append((n,v))
for mk in anch: anch[mk].sort()
FREQ={'de','la','le','les','des','et','a','que','qui','en','l','d','il','ne','du','au','se','sa','son','on','lon','est','un','une','ce','y'}
def bracket(c):
    n,mk=mark(c)
    if n is None or mk in ('+','='): return None
    L=[x for x in anch[mk] if norm(x[1]) not in FREQ]
    i=bisect.bisect_left([x[0] for x in L],n)
    lo=L[i-1] if i>0 else None; hi=L[i] if i<len(L) else None
    if lo and hi: return '%s…%s'%(lo[1],hi[1])
    return None
rows=[];stat=collections.Counter()
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'):
    for g in r['groups'].split():
        if g=='-': continue
        c=g.rstrip('?')
        k=K.get(c)
        if k and (k['class'].startswith('aligned (2+') or 'agrees with 1808' in k['class']):
            st,v='aligned',k['value']
        elif k and k['class']=='aligned (1 witness)':
            st,v='aligned-1',k['value']
        elif c in H and not (k and k['class'].startswith('conflict')):
            st,v='known-1808',H[c][0]
        elif k and k['class'].startswith('conflict'):
            st,v='unread-conflict',''
        elif k and 'null' in k['class']:
            st,v='null?',''
        else:
            b=bracket(c); st,v=('bracketed',b) if b else ('unread','')
        if g.endswith('?') and st!='unread': st=st  # doubtful transcription kept
        rows.append((r['side'],r['line'],g,st,v)); stat[st]+=1
N=len(rows)
with open(sys.argv[2]+'_groups.tsv','w',encoding='utf-8') as f:
    f.write('side\tline\tgroup\tstatus\tvalue\n')
    for x in rows: f.write('\t'.join(x)+'\n')
# assembled reading
def show(st,v):
    if st=='aligned': return v
    if st=='aligned-1': return v+'¹'
    if st=='known-1808': return v+'°'
    if st=='bracketed': return '['+v+']'
    if st=='null?': return '·'
    return '□'
s=[]
for x in rows:
    t=show(x[3],x[4]); s.append(t)
txt=' '.join(s)
import re
txt=re.sub(r'(\S)- -(\S)',r'\1\2',txt); txt=re.sub(r'(\S)- (\S)',r'\1\2',txt); txt=re.sub(r'(\S) -(\S)',r'\1\2',txt)
open(sys.argv[2]+'_reading.txt','w',encoding='utf-8').write(txt+'\n')
strict=stat['aligned']; loose=strict+stat['aligned-1']+stat['known-1808']
print('groups=%d aligned=%d (%.0f%%) +single+1808=%d (%.0f%%) bracketed=%d null?=%d conflict=%d unread=%d'%(N,strict,100*strict/N,loose,100*loose/N,stat['bracketed'],stat['null?'],stat['unread-conflict'],stat['unread']))
