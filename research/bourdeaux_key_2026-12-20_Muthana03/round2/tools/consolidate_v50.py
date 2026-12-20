"""Collect aligned pieces per code over all documents; write berlin key (consistent entries)."""
import sys,csv,collections
sys.path.insert(0,'.')
from common import norm, prior_key
DOCS=sys.argv[1].split(',')   # e.g. 57,94,65a,81a,65b,97b
out=sys.argv[2]
minocc=int(sys.argv[3]) if len(sys.argv)>3 else 2
P=prior_key()
occ=collections.defaultdict(list)
for d in DOCS:
    for r in csv.DictReader(open(("../data/%s/al%s.tsv"%tuple(d.split("/"))) if "/" in d else "../data/al%s.tsv"%d,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        g=r['group'].rstrip('?')
        if not g or g=='-': continue
        if r['piece']=='<null>': occ[g].append((d,'<null>',''))
        elif r['piece']!='<skip>': occ[g].append((d,r['piece'],r['word']))
rows=[]
for g,L in occ.items():
    vals=collections.Counter(norm(p) if p!='<null>' else '<null>' for _,p,_ in L)
    v,n=vals.most_common(1)[0]
    pv=P.get(g,('','',''))
    tot=len(L)
    agree_prior = pv[0] and norm(pv[0])==v
    status=''
    if v=='<null>': status='null?'
    elif (n>=minocc and n/tot>=0.6) or (n>=3 and n/tot>=0.5): status="aligned-multi"
    elif agree_prior: status='aligned+1808'
    elif n==1 and tot==1: status='aligned-single'
    else: status='conflict'
    # representative piece label with hyphens from first matching occurrence
    lab=next((p for _,p,_ in L if norm(p)==v or p==v),v)
    rows.append((g,lab,status,n,tot,pv[0],pv[1],'; '.join('%s:%s(%s)'%(d,p,w) for d,p,w in L)))
rows.sort(key=lambda r:(r[0][-1] if not r[0][-1].isdigit() else '', int(''.join(c for c in r[0] if c.isdigit()))))
with open(out,'w',encoding='utf-8') as f:
    f.write('code\tvalue\tstatus\tn_agree\tn_occ\tprior1808\tprior_class\toccurrences\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
c=collections.Counter(r[2] for r in rows); print(c, len(rows))
# feedback key: aligned-multi and aligned+1808
with open(out.replace('.tsv','_fb.tsv'),'w',encoding='utf-8') as f:
    f.write('code\tvalue\tstatus\n')
    for r in rows:
        if r[2] in ('aligned-multi','aligned+1808'): f.write('%s\t%s\t%s\n'%(r[0],r[1],r[2]))
