import sys
from corp import *
def kwic(g,h=None,w=6,out=None):
    res=[]
    for hh in ('H1','H2'):
        if h and hh!=h: continue
        for k,gs in sorted(H[hh].items(),key=lambda kv:(str(T[kv[0]]['date']),kv[0])):
            for i,x in enumerate(gs):
                if x==g:
                    res.append('%s %s %s %3d  %s [%s] %s'%(hh,k,T[k]['date'],i,' '.join(gs[max(0,i-w):i]).rjust(5*w),x,' '.join(gs[i+1:i+1+w])))
    return res
if __name__=='__main__':
    for g in sys.argv[1:]:
        print('==',g); print('\n'.join(kwic(g)))
