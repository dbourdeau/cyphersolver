import sys,re
from lib import *
def words(n):
    w=[]
    for l in open(f'{D}/CLAIR-{n}.txt',encoding='utf8'):
        l=l.strip()
        if not l or l.startswith('#'): continue
        w+=l.split()
    return w
if __name__=='__main__':
    n=sys.argv[1]; code=sys.argv[2]; pat=sys.argv[3]
    T=toks(n); W=words(n)
    print([round(i/len(T),3) for i,(t,_) in enumerate(T) if t==code])
    print([round(i/len(W),3) for i,w in enumerate(W) if re.search(pat,w,re.I)])
