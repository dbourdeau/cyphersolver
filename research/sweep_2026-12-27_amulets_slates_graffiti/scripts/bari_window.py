"""Letter counts of the plate against stretches of 624 word initials: share of stretches of each text whose distance (chi2) from their OWN text is at
least the plate's, and the nearest stretch. usage: bari_window.py file..."""
import sys,re,unicodedata,os
from collections import Counter
T=''.join(''.join(l.split()[1:]) for l in open(sys.path[0]+'/bari.txt',encoding='utf-8')); A='ABCDEFGHILMNOPQRSTVXZ'
def ini(f):
    t=open(f,encoding='utf-8',errors='replace').read(); t=re.sub(r'[-¬]\s*\n\s*','',t); t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    return ''.join(w[0] for w in re.findall(r'[a-z]+',t.replace('j','i').replace('u','v'))).upper()
def chi(c,p,n): return sum((c[a]-n*p[a])**2/(n*p[a]) for a in A)
for f in sys.argv[1:]:
    s=''.join(x for x in ini(f) if x in A); n=len(s); g=Counter(s); p={a:(g[a]+1)/(n+len(A)) for a in A}; x=chi(Counter(T),p,624)
    w=[chi(Counter(s[i:i+624]),p,624) for i in range(0,n-624,312)]
    print('%-32s words %7d plate %4.0f  stretches at least as far %5.1f%% of %d'%(os.path.basename(f)[:32],n,x,100*sum(y>=x for y in w)/max(1,len(w)),len(w)))
