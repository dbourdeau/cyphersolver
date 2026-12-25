"""Split a copy into runs of groups with the gloss that covers them."""
import re,unicodedata,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from compare import load,nums
def norm(s):
    s=s.lower().replace('œ','oe').replace('&','et')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
    s=s.replace('j','i').replace('v','u').replace('y','i')
    return s
def gl(g):
    g=re.sub(r'<struck[^>]*>','',g); g=re.sub(r'\[rule[^\]]*\]|\[faint[^\]]*\]|\[second[^\]]*\]|\[written[^\]]*\]','',g)
    g=g.replace('[?]','').replace('[...]',' * ')
    if g.strip() in('-','NONE'): return ''
    g=norm(g); return re.sub(r'[^a-z*| ]',' ',g)
def runs(path,skip=()):
    d=load(path); out=[];cur=None;ph=None
    for k in sorted(d):
        if k[0] in skip: continue
        if ph and k[0]!=ph and not(ph[:3]==k[0][:3]): 
            pass
        ph=k[0]
        c=re.sub(r'<[^>]*>|\[[^\]]*\]',' ',d[k]['C']); parts=[p for p in re.split(r'(\{[^}]*\})',c) if p.strip()]
        rs=[p for p in parts if not p.startswith('{') and nums(p)]
        g=[x.strip() for x in gl(d[k]['G']).split('|')]
        g=[x for x in g]
        if not rs:
            cur=None; continue
        if len(g)<len(rs): g=g+['']*(len(rs)-len(g)) if len(g)>1 or len(rs)==1 else [g[0]]+['*']*(len(rs)-1)
        if len(g)>len(rs): g=g[:len(rs)-1]+[' '.join(g[len(rs)-1:])]
        i=0
        for p in parts:
            if p.startswith('{'): cur=None; continue
            n=nums(p)
            if not n: continue
            if cur is None: cur={'id':'%s-%02d'%k,'n':[],'g':''}; out.append(cur)
            cur['n']+=n; cur['g']+=' '+g[i]; i+=1
    for r in out: r['g']=re.sub(r'\s+',' ',r['g']).strip()
    return out
if __name__=='__main__':
    for r in runs(sys.argv[1],('006R',)): print(r['id'],' '.join(r['n']),'=>',r['g'])
