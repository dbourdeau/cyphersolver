import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from judgments import J
base=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # judge/r4 (was the working folder's absolute path; changed 4 Dec 2026)
tot=[0,0]; summary=[]
for p in 'ABCD':
    rows=[]; idx=0; S=0; nulls=0
    lines=[l for l in open(f'{base}/in/page_{p}.txt',encoding='utf-8') if not l.startswith('#') and l.strip()]
    for l in lines:
        lab, rest = l.rstrip('\n').split(None,1)
        groups=[g.strip() for g in rest.split(' | ')]
        segs=J[p][lab]
        n=sum(s[0] for s in segs)
        assert n==len(groups), (p,lab,n,len(groups))
        k=0
        for cnt,lb,note in segs:
            span=' '.join(groups[k:k+cnt])
            for g in groups[k:k+cnt]:
                idx+=1
                if g=='∅': nulls+=1
                if lb=='S': S+=1
                rows.append(f'{idx}\t{lab}\t{g}\t{"SENSE" if lb=="S" else "NOT"}\t[{span}] {note}')
            k+=cnt
    with open(f'{base}/out/JUDGE_page_{p}.tsv','w',encoding='utf-8') as f:
        f.write('index\tline\tvalue\tverdict\tnote\n'+'\n'.join(rows)+'\n')
    summary.append((p,idx,S,nulls)); tot[0]+=idx; tot[1]+=S
for p,n,s,z in summary: print(f'{p}: {s}/{n} = {s/n*100:.2f}%  (∅ {z}, all NOT)')
print(f'pooled: {tot[1]}/{tot[0]} = {tot[1]/tot[0]*100:.2f}%')
