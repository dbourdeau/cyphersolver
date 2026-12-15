"""One-shot measure for 271-4-3 (18). Key = gameiro1824 key_v1.tsv as published (ajbeling, PR #1583), unchanged.
Usage: python3 -I measure18.py CONS_18.txt RAW|NORM
RAW  = tokens exactly as in the consensus transcription (signs absent from the key are dropped as nulls)
NORM = declared sign-name mapping: br->lr, rp->rx, np->nx, dp->dx (letter-shape naming only; the key is untouched)
S = share of decoded letters covered by lexicon words of >=4 letters (best segmentation); 200 witnesses = key values
shuffled among its signs. PASS: S>=0.85 and S>=max(witnesses)+0.30."""
import sys,csv,random,re,unicodedata,os
random.seed(18250520)
H=os.path.dirname(os.path.abspath(__file__))
mode=sys.argv[2]
key={}
for r in csv.DictReader(open(H+'/key_v1.tsv'),delimiter='\t'):
    v=r['value']
    if v=='unread' or v=='null': continue
    key[r['sign']]='' if v.startswith('-') else v
MAP={'br':'lr','rp':'rx','np':'nx','dp':'dx'}
def norm(w):
    w=w.lower().replace('ç','s')
    w=''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn')
    return w.replace('z','s')
LEX=set()
for f in ('pt_50k.txt','pt_br_50k.txt'):
    for l in open(H+'/'+f,encoding='utf-8'):
        p=l.split()
        if p and p[0].isalpha():
            n=norm(p[0]);LEX.add(n)
            if n.endswith('am'):LEX.add(n[:-2]+'ao')
LEX.update(['he','hum','huma','humas','huns','mui','ahi','elrei'])
toks=[]
for l in open(sys.argv[1]):
    p=l.split()[1:]
    for t in p:
        if t in (',',';'):continue
        t=t.strip('[]')
        if mode=='NORM': t=MAP.get(t,t)
        toks.append(t)
def decode(K):
    s=[];unk=0
    for t in toks:
        if t in K: s.append(K[t])
        else: unk+=1
    return ''.join(s),unk
def ws(s):
    n=len(s);best=[0]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for j in range(max(0,i-20),i-1):
            w=s[j:i]
            if w in LEX: best[i]=max(best[i],best[j]+(len(w) if len(w)>=4 else 0))
    return best[n]/n if n else 0
txt,unk=decode(key);S=ws(txt)
sg=list(key);vals=list(key.values());nul=[]
for _ in range(200):
    v=vals[:];random.shuffle(v);nul.append(ws(decode(dict(zip(sg,v)))[0]))
cov=1-unk/len(toks)
print(mode,'groups',len(toks),'coverage',round(cov,4),'S',round(S,4),'witness_max',round(max(nul),4),'witness_mean',round(sum(nul)/200,4),
 'PASS',S>=0.85 and S>=max(nul)+0.30)
print(txt)
