# DFS alignment: codes -> substrings (len 1..MAXL), each code one value; prefix match of plaintext.
import sys,re
sys.setrecursionlimit(100000)
def norm(s): s=s.lower().replace('v','u').replace('j','i'); return re.sub('[^a-z]','',s)
def load_cipher(path,segs,lines=None):
    seq=[]
    for l in open(path):
        if l.startswith('#'): continue
        s,ln,g=l.rstrip('\n').split('\t')
        if s in segs and (lines is None or ln in lines):
            seq+= [x.rstrip('?') for x in g.split('.')]
    return seq
def load_slip(path):
    d={}
    for l in open(path):
        if l.startswith('#'): continue
        s,t=l.rstrip('\n').split('\t'); d[s]=t
    return d
def solve(seq,pt,maxl=3,fixed=None,allow_null=False):
    best=[0,None]
    key=dict(fixed or {})
    out=[]
    def dfs(i,p):
        if i>best[0]: best[0]=i; best[1]=(list(out),dict(key))
        if i==len(seq): return True
        c=seq[i]
        if c in key:
            v=key[c]
            if pt.startswith(v,p):
                out.append(v)
                if dfs(i+1,p+len(v)): return True
                out.pop()
            return False
        lens=range(0 if allow_null else 1,maxl+1)
        for L in lens:
            if p+L>len(pt): break
            v=pt[p:p+L]
            key[c]=v; out.append(v)
            if dfs(i+1,p+L): return True
            out.pop(); del key[c]
        return False
    ok=dfs(0,0)
    return ok,best,key,out
