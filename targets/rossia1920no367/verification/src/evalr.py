import glob,re,json,sys,subprocess
S='$WORK/scratchpad/l12227'
def dec(ct,W,p):
    N=len(ct); L=[N//W+(c<N%W) for c in range(W)]; pl=[None]*N; off=0
    for k,c in enumerate(p):
        for r in range(L[c]): pl[r*W+c]=ct[off+r]
        off+=L[c]
    return ''.join(pl)
def load(t): return re.sub(r'[^a-z.?]','',open(S+'/ctl/%s.txt'%t if not t.startswith('ct') else S+'/'+t+'.txt').read())
def best(t):
    R={}
    for f in glob.glob(S+'/runs/%s_W*_s*.out'%t):
        m=re.search(r'W=(\d+) N=\d+ best (\S+) perm (\S+)',open(f).read())
        if not m: continue
        W=int(m.group(1)); v=float(m.group(2)); p=list(map(int,m.group(3).split(',')))
        if W not in R or v>R[W][0]: R[W]=(v,p)
    return R
if __name__=='__main__':
    keys=json.load(open(S+'/rossia_keys.json')); syn=json.load(open(S+'/ctl/syn_truth.json'))
    truth={'6608':(25,keys['6608']['readout_order_zero_based']),'9497':(29,keys['6607']['readout_order_zero_based'])}
    for t in sys.argv[1:]:
        R=best(t); ct=load(t)
        if t in truth: W0,p0=truth[t]; ref=dec(ct,W0,p0)
        else: W0=syn[t]['W']; ref=syn[t]['plain']
        bw=max(R,key=lambda w:R[w][0])
        out=dec(ct,bw,R[bw][1]); ag=sum(a==b for a,b in zip(out,ref))/len(ref)
        print(t,'vraie W',W0,'| meilleure W',bw,'%.4f'%R[bw][0],'| accord %.1f%%'%(100*ag),'|',' '.join('%d:%.3f'%(w,R[w][0]) for w in sorted(R)),'| PASS' if bw==W0 and ag>=0.9 else '| ECHEC')
