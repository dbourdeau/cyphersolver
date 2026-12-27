import sys; sys.path.insert(0,sys.argv[1]); from leaves import *
out,n,k,reg,W=sys.argv[2:7]; c=man(n); im=img(c,int(k)-1,n,int(W),reg); print(c[int(k)-1]['label'],im.size); im.save(out,quality=92)
