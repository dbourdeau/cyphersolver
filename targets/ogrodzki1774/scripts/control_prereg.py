#!/usr/bin/env python3
"""Run the pre-registered word-level control (prereg/CONTROL_PREREG.md). usage: control_prereg.py key.tsv tx1 tx2"""
import sys,re,csv,glob,unicodedata,random,json
keyf,txs=sys.argv[1],sys.argv[2:]
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ł','l')) if 'a'<=c<='z' or c==' ')
words=set()
for f in sorted(glob.glob('/home/claude/zablocki1780/cs/targets/deboli1789/clear/*.txt')):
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
    return ''.join(c for c in norm(''.join(out)) if c!=' ')
def score(pgs,K):
    cov=tot=0
    for g in pgs:
        s=stream(g,K); cov+=cover(s); tot+=len(s)
    return cov/tot
real=score(pages,KEY)
codes=list(KEY); vals=[KEY[c] for c in codes]
syl=[c for c in codes if '½' not in c and 6<=int(c)<=388]; sylv=[KEY[c] for c in syl]
flat=[x for g in pages for x in g]; sizes=[len(g) for g in pages]
res={'real_coverage':real,'lexicon_size':len(words),'letters':[len(stream(g,KEY)) for g in pages]}
def summ(xs): return dict(mean=sum(xs)/len(xs),max=max(xs),ge_real=sum(x>=real for x in xs),rank=1+sum(x>=real for x in xs))
for seed in (20261112,7):
    r=random.Random(seed); a=[]
    for _ in range(5000):
        v=vals[:]; r.shuffle(v); a.append(score(pages,dict(zip(codes,v))))
    r=random.Random(seed); b=[]
    for _ in range(5000):
        f=flat[:]; r.shuffle(f); b.append(score([f[:sizes[0]],f[sizes[0]:]],KEY))
    r=random.Random(seed); a2=[]
    for _ in range(5000):
        v=sylv[:]; r.shuffle(v); K=dict(KEY); K.update(zip(syl,v)); a2.append(score(pages,K))
    res[f'A_key_shuffle_{seed}']=summ(a); res[f'B_ct_shuffle_{seed}']=summ(b); res[f'A2_syllabary_shuffle_{seed}']=summ(a2)
res['PASS']=all(res[f'{k}_{s}']['ge_real']==0 for k in ('A_key_shuffle','B_ct_shuffle') for s in (20261112,7))
print(json.dumps(res,indent=1))
