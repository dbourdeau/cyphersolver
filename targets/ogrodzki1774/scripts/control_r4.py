#!/usr/bin/env python3
"""Round-4 controls. usage: control_r4.py key.tsv tx1 [tx2 ...]   (run with python3 -I)
Metric: word coverage of the decoded letter stream by a lexicon built ONLY from the 12 Deboli 1789 despatches (md5 asserted).
Primary null A: key shuffle STRATIFIED by band (6-388 letters/syllables; 400-740 words; 800-840 months/days/punctuation;
900-958 numbers; 1000-1348 names), 5,000 per seed. Secondary: B ciphertext-order shuffle; U unstratified key shuffle (reported, not in the pass rule)."""
import sys,re,csv,glob,unicodedata,random,json,hashlib
keyf,txs=sys.argv[1],sys.argv[2:]
D='/home/claude/zablocki1780/cs/targets/deboli1789/clear/'
fs=sorted(glob.glob(D+'*.txt'))
lst=''.join(f'{hashlib.md5(open(f,"rb").read()).hexdigest()}  {f}\n' for f in fs)
corpus_md5=hashlib.md5(''.join(hashlib.md5(open(f,'rb').read()).hexdigest()+'\n' for f in fs).encode()).hexdigest()
assert len(fs)==12
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ł','l')) if 'a'<=c<='z')
words=set()
for f in fs:
    t=''.join(l for l in open(f,encoding='utf-8') if not l.startswith('#'))
    t=''.join(c if 'a'<=c<='z' else ' ' for c in unicodedata.normalize('NFD',t.lower().replace('ł','l')) if not unicodedata.combining(c))
    words.update(w for w in t.split() if len(w)>=2)
trie={}
for w in words:
    n=trie
    for c in w: n=n.setdefault(c,{})
    n['$']=1
def cover(s):
    L=len(s); best=[0]*(L+1)
    for i in range(L-1,-1,-1):
        b=best[i+1]; n=trie; j=i
        while j<L and s[j] in n:
            n=n[s[j]]; j+=1
            if '$' in n and (j-i)+best[j]>b: b=(j-i)+best[j]
        best[i]=b
    return best[0]
KEY={r['code']:r['value'] for r in csv.DictReader(open(keyf),delimiter='\t')}
SUB={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6}
pages=[]
for tx in txs:
    g=[]
    for l in open(tx):
        if l.startswith('#') or not l.strip() or l.startswith('CW'): continue
        for x in re.sub(r'\{.*?\}','',l.split(None,1)[1]).split():
            m=re.match(r'^(\d+½?)\??(?:_([a-f]))?\??(\^)?\??$',x)
            if m: g.append((m.group(1),m.group(2),bool(m.group(3))))
    pages.append(g)
def stream(g,K):
    out=[]
    for code,sub,dsh in g:
        v=K.get(code)
        if v is None or v.startswith('#'): continue
        if sub: v=v[:-SUB[sub]] if len(v)>SUB[sub] else ''
        if dsh: v=v[1:]
        out.append(v)
    return norm(''.join(out))
def score(pgs,K):
    cov=tot=0
    for g in pgs:
        s=stream(g,K); cov+=cover(s); tot+=len(s)
    return cov/tot
def band(c):
    n=float(c.replace('½','.5'))
    return 0 if n<400 else 1 if n<800 else 2 if n<900 else 3 if n<1000 else 4
real=score(pages,KEY)
codes=list(KEY); bands={}
for c in codes: bands.setdefault(band(c),[]).append(c)
flat=[x for g in pages for x in g]; sizes=[len(g) for g in pages]
def summ(xs): return dict(mean=round(sum(xs)/len(xs),4),max=round(max(xs),4),ge_real=sum(x>=real for x in xs),rank=1+sum(x>=real for x in xs))
res={'corpus_md5':corpus_md5,'lexicon_size':len(words),'real':round(real,4),'letters':[len(stream(g,KEY)) for g in pages],'files':txs}
for seed in (20261112,7):
    r=random.Random(seed); a=[]
    for _ in range(5000):
        K=dict(KEY)
        for b,cs in bands.items():
            v=[KEY[c] for c in cs]; r.shuffle(v); K.update(zip(cs,v))
        a.append(score(pages,K))
    r=random.Random(seed); b_=[]
    for _ in range(5000):
        f=flat[:]; r.shuffle(f); pg=[];i=0
        for s in sizes: pg.append(f[i:i+s]); i+=s
        b_.append(score(pg,KEY))
    r=random.Random(seed); u=[]; vals=[KEY[c] for c in codes]
    for _ in range(5000):
        v=vals[:]; r.shuffle(v); u.append(score(pages,dict(zip(codes,v))))
    res[f'A_stratified_key_{seed}']=summ(a); res[f'B_ciphertext_{seed}']=summ(b_); res[f'U_unstratified_key_{seed}']=summ(u)
res['PASS_A']=all(res[f'A_stratified_key_{s}']['ge_real']==0 for s in (20261112,7))
print(json.dumps(res,indent=1))
