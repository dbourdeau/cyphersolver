# Single pre-registered measure. Usage: python3 -I measure.py <workdir>
import sys,json,random,re
W=sys.argv[1]
def norm(s): s=s.lower().replace('v','u').replace('j','i'); return re.sub('[^a-z]','',s)
key=json.load(open(W+'/prereg/key_train.json'))
ref={}
for l in open(W+'/prereg/reference_holdout.tsv'):
    if l.startswith('#'): continue
    s,t=l.rstrip('\n').split('\t'); ref[s]=norm(t)
hold={'P1tail':[]}
for l in open(W+'/prereg/cipher_frozen.tsv'):
    if l.startswith('#'): continue
    s,ln,g=l.rstrip('\n').split('\t')
    codes=[x.rstrip('?') for x in g.split('.')]
    if s=='P1' and ln in ('v5.L01','v5.L02'): hold['P1tail']+=codes
    elif s in ('P2','P3','P4','P5','P6','P7','P8'): hold.setdefault(s,[]); hold[s]+=codes
def lev(a,b):
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]
        for j,cb in enumerate(b,1):
            cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb)))
        prev=cur
    return prev[-1]
def dec(k,codes): return ''.join(k[c] if c in k else '?' for c in codes)
def score(k):
    tot=0; L=0
    for s in ref:
        d=dec(k,hold[s]); tot+=lev(d,ref[s]); L+=len(ref[s])
    return 1-tot/L, L
S,L=score(key)
codes=list(key); vals=[key[c] for c in codes]
rng=random.Random(1677)
wit=[]
for _ in range(200):
    v=vals[:]; rng.shuffle(v); wit.append(score(dict(zip(codes,v)))[0])
cov=sum(1 for s in hold for c in hold[s] if c in key)/sum(len(hold[s]) for s in hold)
print(json.dumps({'S':round(S,4),'ref_chars':L,'holdout_groups':sum(len(v) for v in hold.values()),'code_coverage':round(cov,4),
 'witness_max':round(max(wit),4),'witness_mean':round(sum(wit)/len(wit),4),
 'PASS':S>=0.85 and S>=max(wit)+0.30},indent=1))
for s in ref: print(s,'|',dec(key,hold[s]),'|',ref[s])
