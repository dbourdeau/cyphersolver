"""All leaves of given Vatican books at 1000 px, one request every 2.1 s. python vdl.py book ... (cwd = cache folder with man/ pg/)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from leaves import *
SK=('piatto','dorso','taglio','scala','risguardia.ant.v0','legacc')
for n in sys.argv[1:]:
    c=man(n); ok=bad=0
    for i,x in enumerate(c):
        if x['label'].startswith(SK): continue
        im=img(c,i,n,1000); ok+=bool(im); bad+=not im
        if not im: print('missing',n,i+1,x['label'],flush=True)
    print('DONE',n,ok,bad,flush=True)
