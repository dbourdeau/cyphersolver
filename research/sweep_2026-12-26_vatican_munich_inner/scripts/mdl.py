"""All pages of given Munich scans at 1000 px, one request every 2.2 s. python mdl.py bsb ... (cwd = cache folder)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mdz import *
for b in sys.argv[1:]:
    t,L=man(b); ok=bad=0
    for n in range(1,len(L)+1):
        im=img(b,n,1000) or img(b,n,1000); ok+=bool(im); bad+=not im
    print('DONE',b,ok,bad,t[:60],flush=True)
