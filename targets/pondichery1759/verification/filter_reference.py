# Mechanical filter: a reference token whose code is not in key_v1.tsv becomes '?'. Reads key_v1.tsv, holdout_v1.txt and reference_raw.txt next to this file; 'write' as first argument writes reference_v1.txt.
import os, sys
D=os.path.dirname(os.path.abspath(__file__))+os.sep
key={l.split('\t')[0] for l in open(D+'key_v1.tsv',encoding='utf-8') if l.strip() and not l.startswith('#')}
H=open(D+'holdout_v1.txt',encoding='utf-8').read().split('\n')
R=open(D+'reference_raw.txt',encoding='utf-8').read().split('\n')
assert len(H)==len(R),(len(H),len(R))
out=[];cov=0;counted=0;glossed=0;ngr=0
for hl,rl in zip(H,R):
    h=hl.split();r=rl.split();assert len(h)==len(r),(hl,rl)
    o=[]
    for a,b in zip(h,r):
        if a in('|','?'): o.append(b);continue
        ngr+=1
        if b!='?': glossed+=1
        if a in key:
            cov+=1
            if b!='?': counted+=1
            o.append(b)
        else: o.append('?')
    out.append(' '.join(o))
if len(sys.argv)>1 and sys.argv[1]=='write':
    open(D+'reference_v1.txt','w',encoding='utf-8').write('\n'.join(out))
print('groupes',ngr,'glosés lus',glossed,'codes dans la clé',cov,'COMPTÉS (clé + glose lue)',counted)
