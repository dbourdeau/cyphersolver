# quick consistency check of align_v6_pairs.txt: internal conflicts and disagreements with key_v5_DRAFT (S/P). python3 -I scripts/chk6.py [despatch]
import re,sys,collections
norm=lambda v: v.lower().replace('-','').replace('_',' ')
k5={}
for l in open('key/key_v5_DRAFT.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>3 and p[0].isdigit(): k5[p[0]]=(p[1],p[2],p[4])
obs=collections.defaultdict(list); n=0; cc=collections.Counter()
for l in open('transcription/align_v6_pairs.txt',encoding='utf8'):
    m=re.match(r'(\d+) (\S+) \| (.*)',l)
    if not m or (len(sys.argv)>1 and m.group(1)!=sys.argv[1]): continue
    for i,t in enumerate(m.group(3).split()):
        g,rest=t.split('=',1); v,c=rest.rsplit('/',1); g=g.lstrip('~'); n+=1; cc[c]+=1
        obs[g].append((v,c,'%s/%d'%(m.group(2),i+1)))
print('tokens',n,dict(cc),'types',len(obs))
for g,L in sorted(obs.items(),key=lambda x:(int(re.match(r'\d+',x[0]).group()),x[0])):
    vs=set(norm(v) for v,c,e in L if c in 'SPT')
    if len(vs)>1: print('INTERNAL',g,[(v,c,e) for v,c,e in L])
    b=re.match(r'\d+',g).group()
    if b in k5 and k5[b][1] in 'SP' and vs and norm(k5[b][0]) not in vs: print('V5DIFF',g,'v5=',k5[b],'v6=',sorted(vs),[e for v,c,e in L][:3])
