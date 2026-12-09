# Word-level reading classes from alignment_full.tsv + slip_full.txt
import collections,json,re,sys
W=sys.argv[1]
def normw(s): return re.sub('[^a-z]','',s.lower().replace('v','u').replace('j','i'))
slip={l.split('\t')[0]:l.rstrip('\n').split('\t')[1] for l in open(W+'/slip_full.txt') if not l.startswith('#')}
rows=[l.rstrip('\n').split('\t') for l in open(W+'/alignment_full.tsv') if not l.startswith('#')]
agree=collections.Counter(r[2] for r in rows if r[5]=='')
seg=collections.OrderedDict()
for r in rows: seg.setdefault(r[0],[]).append(r)
tot=collections.Counter(); out=[]
for s,rr in seg.items():
    words=slip[s].split()
    # char -> class
    pt=''.join(normw(w) for w in words); cls=['rest']*len(pt)
    # rebuild positions: walk groups consuming values in order (skips = uncovered chars)
    p=0
    for r in rr:
        v=r[3]
        q=pt.find(v,p) if v else p
        if v and q!=-1 and q-p<=2:
            c='irr' if r[5] else ('sure' if agree[r[2]]>=2 else 'prob')
            for i in range(q,q+len(v)): cls[i]=c
            p=q+len(v)
    i=0; rend=[]
    for w in words:
        n=len(normw(w)); cs=set(cls[i:i+n]); i+=n
        k='irr' if 'irr' in cs else 'rest' if 'rest' in cs else 'prob' if 'prob' in cs else 'sure'
        tot[k]+=1; tot['chars_'+k]+=n
        rend.append(w if k=='sure' else '{%s}'%w if k=='prob' else '[%s]'%w if k=='rest' else '‹%s›'%w)
    out.append((s,' '.join(rend)))
for s,t in out: print(s+'\t'+t)
print('#',dict(tot))
