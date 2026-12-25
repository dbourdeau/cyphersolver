"""null_test.py [TRANSCRIPTION.tsv] (default transcription/transcription_A.tsv): score the frozen key_train.tsv against random same-length clerk words (200 shuffles)."""
import os as _os; _os.chdir(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
import random,re,sys,unicodedata
def norm_c(w): return re.sub(r'\(\?\)','',w).replace('b','6').replace('9','g').strip(',.=')
def norm_p(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub('[^a-z]','',w)
K={}
for l in open('verification/key_train.tsv'):
    s,v=l.rstrip('\n').split('\t'); K[s]={x.split(':')[0] for x in v.split()}
rows=[]
for ln in open(sys.argv[1] if len(sys.argv) > 1 else 'transcription/transcription_A.tsv',encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    lid,c,p=ln.rstrip('\n').split('\t'); c=re.sub(r'\[[^\]]*\]',' ',c); p=p.split('|')[0]
    rows.append((lid,[norm_c(x) for x in c.split() if norm_c(x)],[norm_p(x) for x in p.split() if norm_p(x)]))
train=tuple('229.0%d'%i for i in range(1,9))
test=[(c,p) for lid,cw,pw in rows if not lid.startswith(train) and len(cw)==len(pw) for c,p in zip(cw,pw) if c not in('rd','sq')]
allp=[p for lid,cw,pw in rows for p in pw]
def agree(c,p): return len(c)==len(p) and all(a in K and b in K[a] for a,b in zip(c,p))
real=sum(agree(c,p) for c,p in test)/len(test)
random.seed(1); res=[]
for _ in range(200):
    sh=[(c,random.choice([q for q in allp if len(q)==len(c)] or [''])) for c,p in test]
    res.append(sum(agree(c,p) for c,p in sh)/len(sh))
print(f'real {real:.3f}; null mean {sum(res)/len(res):.3f} max {max(res):.3f}')
