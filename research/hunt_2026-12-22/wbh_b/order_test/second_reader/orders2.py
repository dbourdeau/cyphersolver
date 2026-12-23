import json,glob,re,os
B='C:/Users/dbour/cypher-hunt500b/targets/'
def harvest():
    out={}
    fs=[f for f in glob.glob(B+'*/key*.json')+glob.glob(B+'*/*/key*.json')+glob.glob(B+'*/*/*key*.json')+glob.glob(B+'*/*/*/*key*.json')]
    def walk(o,p,ks):
        if isinstance(o,dict):
            for k,v in o.items(): walk(v,p,ks+[k])
        elif isinstance(o,list):
            if 12<=len(o)<=45 and all(isinstance(x,int) for x in o):
                m=min(o)
                if m in(0,1) and sorted(o)==list(range(m,m+len(o))):
                    t=tuple(x-m for x in o); inv=[0]*len(t)
                    for i,x in enumerate(t): inv[x]=i
                    if t==tuple(range(len(t))): return
                    for q,s in((t,''),(tuple(inv),'^-1')):
                        out.setdefault(q,(p+':'+'/'.join(map(str,ks))[-50:]+s))
            else:
                for i,v in enumerate(o): walk(v,p,ks+[i])
    for f in sorted(set(fs)):
        if os.path.getsize(f)>3e6: continue
        try: walk(json.load(open(f,encoding='utf8')),f[len(B):].replace('\\','/'),[])
        except Exception as e: print('bad',f,e)
    return out
if __name__=='__main__':
    o=harvest(); print(len(o),'perms incl inverses')
    for k,v in o.items():
        if not v.endswith('^-1'): print(len(k),v)
