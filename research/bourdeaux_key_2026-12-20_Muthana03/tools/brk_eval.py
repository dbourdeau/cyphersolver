import csv,sys,collections,subprocess,bisect
sys.path.insert(0,'.')
from common import norm,mark
docs=['57','94','65a','81a','65b','97b']
FREQ={'de','la','le','les','des','et','a','que','qui','en','l','d','il','ne','du','au','se','sa','son','on','lon','est','un','une','ce','y'}
tot=hit=0; widths=[]
for X in docs:
    subprocess.run([sys.executable,'-I','consolidate.py',','.join(d for d in docs if d!=X),'../data/cv.tsv'],capture_output=True)
    R={r['code']:r for r in csv.DictReader(open('../data/cv.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
    anch=collections.defaultdict(list)
    for c,r in R.items():
        if r['status'] in('aligned-multi','aligned+1808') and not r['value'].startswith('-') and norm(r['value']) not in FREQ:
            n,mk=mark(c)
            if n is not None: anch[mk].append((n,norm(r['value'])))
    for mk in anch: anch[mk].sort()
    for r in csv.DictReader(open('../data/al%s.tsv'%X,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        c=r['group'].rstrip('?'); p=r['piece']
        if not c or c in R or p in('<null>','<skip>') or p.startswith('-'): continue
        n,mk=mark(c)
        if n is None or mk in('+','='): continue
        if norm(p) in FREQ: continue
        L=anch[mk]; i=bisect.bisect_left([x[0] for x in L],n)
        if i==0 or i==len(L): continue
        lo,hi=L[i-1][1],L[i][1]; v=norm(p)
        tot+=1
        if lo[:2]<=v[:2]<=hi[:2] or (hi<lo and (v[:2]>=lo[:2] or v[:2]<=hi[:2]) and False): hit+=1
print('unseen word-initial groups with neighbours:',tot,'value inside bracket (2-letter prefix):',hit,'= %.0f%%'%(100*hit/max(1,tot)))
from common import in_section
t=h=0
for X in docs:
    for r in csv.DictReader(open('../data/al%s.tsv'%X,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        c=r['group'].rstrip('?'); p=r['piece']
        if not c or p in('<null>','<skip>') or p.startswith('-') or norm(p) in FREQ: continue
        n,mk=mark(c)
        if n is None or mk in('+','='): continue
        t+=1; h+= bool(in_section(norm(p)[0],mk))
print('word-initial non-frequent pieces in the section letter range of their mark: %d/%d = %.0f%%'%(h,t,100*h/t))
