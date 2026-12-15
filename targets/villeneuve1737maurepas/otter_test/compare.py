"""Otter-key test (catalogue 538): compare key K2 (key.tsv) with page 1 of George Lasry's Villeneuve -> Otter key.
Run from the target folder: python3 -I otter_test/compare.py > otter_test/result.txt
Counts codes valued in both keys whose values agree (accents dropped, j=i, v=u); control: 200 random re-pairings, seed 1737."""
import sys,os,random,unicodedata,re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'tools')); from vlib import load_k2
K,ST=load_k2()
def n(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z&]','',s.replace('j','i').replace('v','u'))
L={}
for l in open(os.path.join(ROOT,'otter_test','lasry_key_page1.tsv'),encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    a,b=l.rstrip('\n').split('\t'); L[a]=b
sh=[c for c in L if c in K and K[c]]; shS=[c for c in sh if ST[c]=='S']
ag=lambda cs,Lv: sum(n(Lv[c])==n(K[c]) for c in cs)
print('codes on Lasry page 1:',len(L),'| valued in both keys:',len(sh),'| of which status S in K2:',len(shS))
print('agree, all shared:',ag(sh,L),'/',len(sh),'| agree, S codes:',ag(shS,L),'/',len(shS))
r=random.Random(1737); v0=[L[c] for c in sh]; best=0
for _ in range(200):
    v=v0[:]; r.shuffle(v); best=max(best,ag(sh,dict(zip(sh,v))))
print('control, best of 200 random re-pairings:',best,'/',len(sh))
print('code\tOtter (Lasry)\tK2\tstatus\tagree')
for c in sorted(sh,key=int): print(f"{c}\t{L[c]}\t{K[c]}\t{ST[c]}\t{'yes' if n(L[c])==n(K[c]) else ''}")
