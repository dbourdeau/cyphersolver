import sys, json, urllib.request, urllib.error, concurrent.futures as cf
X='0123456789bcdfghjkmnpqrstvwxz'
def chk(s): return X[sum(i*X.index(c) for i,c in enumerate(s,1) if c in X)%29]
def get(n, pre='btv1b'):
    a=pre+str(n); a=a+chk(a)
    u=f'https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/{a}/manifest.json'
    for _ in range(2):
        try:
            d=json.load(urllib.request.urlopen(u,timeout=30))
            lab=d['label']; lab=list(lab.values())[0][0] if isinstance(lab,dict) else lab
            return n,a,lab,len(d.get('items',[]))
        except urllib.error.HTTPError as e:
            if e.code==404: return n,a,None,0
        except Exception as e: pass
    return n,a,'ERR',0
if __name__=='__main__':
    A,B=int(sys.argv[1]),int(sys.argv[2])
    with cf.ThreadPoolExecutor(14) as ex:
        for r in ex.map(get, range(A,B)): 
            if r[2]: print(*r,sep='|',flush=True)
