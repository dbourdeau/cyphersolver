import sys,re
sys.path.insert(0,__file__.rsplit('/',1)[0])
from em_align import load_cipher
def load_key(f):
    K={}
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p=l.rstrip('\n').split('\t'); K[p[0]]=p[1]
    return K
def decode(toks,K,mark=True):
    return [K.get(t, f'‹{t}›' if mark else '') for t in toks]
if __name__=='__main__':
    K=load_key(sys.argv[1]); toks=load_cipher(sys.argv[2])
    out=decode(toks,K); print(' '.join(out)); 
    print('jetons',len(toks),'inconnus',sum(1 for t in toks if t not in K),file=sys.stderr)
