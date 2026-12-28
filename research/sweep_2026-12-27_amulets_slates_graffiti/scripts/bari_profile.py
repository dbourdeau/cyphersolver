"""Which kind of text has initials distributed like the Bari letters? usage: bari_profile.py files/zip...
chi2 per letter-count against the word initials of each file (>3000 words), all words and without et/in/ad...; range of 624-word samples of the file itself for scale."""
import sys,zipfile,re,random,unicodedata,os
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8'); random.seed(2)
T=''.join(''.join(l.split()[1:]) for l in open(sys.path[0]+'/bari.txt',encoding='utf-8')); A='ABCDEFGHILMNOPQRSTV'; O=Counter(T); n=len(T)
F={'et','in','ad','a','ab','de','ex','e','cvm','vt','per','ac','ed','di','il','la','le','lo','i','gli','da','con','che','del','al','nel','si','non'}
def words(t):
    t=re.sub(r'[-¬]\s*\n\s*','',t); t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r'[a-z]+',t.replace('j','i').replace('u','v').replace('k','c').replace('y','i'))
def chi(c,p,n): return sum((c[a]-n*p[a])**2/(n*p[a]) for a in A)
out=[]
def one(name,t):
    w=words(t)
    for tag,ws in (('all',w),('content',[x for x in w if x not in F])):
        if len(ws)<3000: continue
        s=''.join(x[0] for x in ws).upper(); c=Counter(s); N=sum(c[a] for a in A)+len(A)*.5; p={a:(c[a]+.5)/N for a in A}
        z=[]
        for _ in range(20):
            i=random.randrange(len(s)-624); z.append(chi(Counter(s[i:i+624]),p,624))
        out.append((chi(O,p,n),tag,name,len(ws),sorted(z)[10],max(z)))
for a in sys.argv[1:]:
    if a.endswith('.zip'):
        zf=zipfile.ZipFile(a); [one(f.split('/',1)[-1],zf.read(f).decode('utf-8','replace')) for f in zf.namelist() if f.endswith('.txt')]
    else: one(os.path.basename(a),open(a,encoding='utf-8',errors='replace').read())
out.sort(); print('texts',len(out))
for r in out[:22]: print('%.0f %s %s words %d | own samples median %.0f max %.0f'%r)
