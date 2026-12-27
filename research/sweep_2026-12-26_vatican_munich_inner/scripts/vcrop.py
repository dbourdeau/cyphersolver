import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from leaves import *
for a in sys.argv[1:]:
    o,n,k,r,W=a.split('|'); c=man(n); im=img(c,int(k)-1,n,int(W),r)
    if im: im.save('../sh/'+o,quality=92); print(o,c[int(k)-1]['label'],im.size)
    else: print('missing',a)
