import re,sys,glob
from collections import Counter
def digs(f):
    t=''.join(l for l in open(f) if l[0]!='[')
    t=re.sub(r'\{[^}]*\}','',t); return re.sub(r'[^0-9]','',t)
for f in sorted(glob.glob(sys.argv[1]+'/R*.txt')):
    d=digs(f); c=Counter(d); print(f[-9:],len(d),' '.join('%s:%d'%(k,c[k]) for k in '0123456789'))
