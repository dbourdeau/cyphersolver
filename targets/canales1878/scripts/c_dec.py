import sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from c_load import *
def loadkey(p):
    k={}
    for l in open(p,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        a,b=l.rstrip('\n').split('\t')[:2]; k[a]=b
    return k
if __name__=='__main__':
    k=loadkey(sys.argv[1])
    for line in open(sys.argv[2],encoding='utf-8'):
        if line.startswith('#') or ':' not in line: continue
        lab,body=line.split(':',1); out=[]
        for t in body.split():
            u=t.strip('_')
            if u.rstrip('?').isdigit(): out.append(k.get(u.rstrip('?'),'‹'+u+'›').upper())
            elif u=='??': out.append('‹?›')
            else: out.append(' '+u+' ')
        print(lab+': '+''.join(out))
