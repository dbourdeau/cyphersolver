"""gloss_check.py: letters of the 1716 decipherment written over each cipher line (set E) against the decode of that line.
Agreement = letters of the decode that stand in the same order in the gloss of the page (longest matching blocks), divided by the letters of the decode.
Null: 200 keys with the letter values shuffled among the numbers."""
import re,sys,random,difflib,unicodedata,glob,os
H=os.path.dirname(os.path.abspath(__file__)); T=sys.argv[1]; COP=sys.argv[2]; ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None  # e.g. 0027R,0028L
sys.path.insert(0,T+'/scripts'); import decode as D
key=D.load_key(T+'/key/key_v3.tsv')
def n(s):
    s=re.sub(r'\[[^\]]*\]|\([^)]*\)','',s); s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'); return re.sub('[^a-z]','',s).replace('j','i').replace('v','u').replace('w','u')
pages={}; cur=None
for L in open(COP,encoding='utf-8'):
    L=L.rstrip('\n')
    if L.startswith('=== '): cur=L[4:].split()[0]; pages[cur]=[]; g=None; continue
    if L.startswith('gloss:'): g=(g or '')+L[6:]; continue
    if L.startswith(('#','(...)')) or not L.strip(): continue
    s=re.sub(r'\([^()]*(?:\([^()]*\)[^()]*)*\)','',L); nums=[int(x) for x in re.findall(r'\{[^}]*\}|\d+',s) if x.isdigit()]
    if g and nums: pages[cur].append((g,nums)); g=None
if ONLY: pages={p:l for p,l in pages.items() if any(p.endswith(q) for q in ONLY)}
def score(val):
    m=t=0
    for p,l in pages.items():
        if not l: continue
        for g,nums in l:
            d=''.join(n(val.get(x,'')) for x in nums if x not in CODE); G=n(g)
            sm=difflib.SequenceMatcher(None,d,G,autojunk=False); m+=sum(b.size for b in sm.get_matching_blocks()); t+=len(d)
    return m,t
CODE={k for k,v in dict.items(key) if v[0]=='code'}
val={k:v[1] for k,v in dict.items(key) if v[0]=='letter'}
m,t=score(val); print(f'key v3: {m} of {t} letters stand in the gloss over the same line ({m/t:.3f}); lines {sum(len(l) for l in pages.values())}')
random.seed(1716); best=[]
ks=list(val)
for _ in range(200):
    vs=list(val.values()); random.shuffle(vs); a,b=score(dict(zip(ks,vs))); best.append(a/b)
print(f'200 shuffled keys: mean {sum(best)/200:.3f}, best {max(best):.3f}')
