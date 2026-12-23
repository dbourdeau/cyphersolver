import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *
k={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8')}
for r,ns in nombres(sys.argv[2]):
    if r.startswith(sys.argv[3]): print(r+':',' '.join(f"{n}={k[n][1]}({k[n][2]}{k[n][3]}{';'+k[n][4] if k[n][4] else ''})" if n in k else f'{n}=?' for n in ns))
