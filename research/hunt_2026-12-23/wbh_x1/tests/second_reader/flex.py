import sys,json,re,random
sys.path.insert(0,'.')
from fit import *
def colarr(ct,s,r0,dl,R=34):
    # rows < r0 read from s+r ; rows >= r0 read from s+r+dl
    q=np.arange(R)+s; q[r0:]+=dl
    ok=(q>=0)&(q<len(ct)); out=np.full(R,26); out[ok]=ct[q[ok]]; return out
def score_grid(G):
    return sc(G.reshape(-1))
def flexfit(ct,o,front,R=34,D=4,passes=4,breaks=True):
    W=len(o)
    par=[[34*j-front,R,0] for j in range(W)]
    G=np.stack([colarr(ct,*par[o.index(c)]) for c in range(W)],1)
    best=score_grid(G)
    for ps in range(passes):
        ch=False
        for j in range(W):
            c=o[j]; s0,r0,d0=par[j]
            if s0+R<=0: continue
            cand=[(s0+d,R,0) for d in range(-D,D+1)]
            if breaks: cand+=[(s0+d,r,dl) for d in range(-2,3) for r in range(1,R) for dl in (-1,1)]
            bp=par[j]
            for p in cand:
                G[:,c]=colarr(ct,*p); s=score_grid(G)
                if s>best+1e-9: best=s;bp=list(p);ch=True
            par[j]=bp;G[:,c]=colarr(ct,*bp)
        print(' pass',ps,round(best,1),flush=True)
        if not ch: break
    return best,par,G
if __name__=='__main__':
    ns={};exec(open(B+'research/hunt_2026-12-23/wbh_x1/transcriptions.py',encoding='utf8').read(),ns);T=ns['T']
    G0=T['344'].lower().split()
    g=G0[:]; 
    for i,d in zip([27,41,119],(3,5,5)): g[i]=g[i][:d]+g[i][d+1:]
    ct=np.array([idx(c) for c in ''.join(g).replace('.','_')])
    k=json.load(open(B+'targets/rossia1920/keys.json'));o=k[sys.argv[1]]['readout_order_zero_based'] if sys.argv[1]!='rand' else random.Random(7).sample(range(29),29)
    b,par,G=flexfit(ct,o,100)
    print(sys.argv[1],b)
    for row in G: print(''.join('_' if x==26 else chr(97+x) for x in row))
    json.dump([[int(a) for a in p] for p in par],open('flex_%s.json'%sys.argv[1],'w'))
