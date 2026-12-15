# Robust alignment: DP with key costs + majority re-estimation (EM-like). Training = P1 v4.L01-L14.
import sys,json,collections; sys.path.insert(0,sys.argv[1])
from align import *
W=sys.argv[2]; keyfile=sys.argv[3]; outkey=sys.argv[4]
lines=['v4.L%02d'%i for i in range(1,15)]
rows=[]
for l in open(W+'/cipher_v2.tsv'):
    if l.startswith('#'): continue
    s,ln,g=l.rstrip('\n').split('\t')
    if s=='P1' and ln in lines: rows+= [(ln,x.rstrip('?')) for x in g.split('.')]
seq=[c for _,c in rows]
pt=norm(load_slip(W+'/slip_train.txt')['P1'])
key=json.load(open(keyfile))
INF=1e9
def align(key):
    n=len(seq); m=len(pt)
    D=[[INF]*(m+1) for _ in range(n+1)]; B=[[None]*(m+1) for _ in range(n+1)]
    D[0][0]=0
    # allow skipping plaintext chars before codes (cipher omission)
    for i in range(n+1):
        for p in range(m+1):
            d=D[i][p]
            if d>=INF: continue
            if p<m and d+1.5<D[i][p+1]: D[i][p+1]=d+1.5; B[i][p+1]=('skip',)
            if i==n: continue
            c=seq[i]
            for L in range(0,5):
                if p+L>m: break
                s=pt[p:p+L]
                if c in key:
                    cost=0 if key[c]==s else 2.0
                else:
                    cost=0.6+(0.4 if L==0 else 0)+(0.2 if L==3 else 0)+(0.6 if L==4 else 0)
                if d+cost<D[i+1][p+L]: D[i+1][p+L]=d+cost; B[i+1][p+L]=('code',L)
    pend=min(range(m+1),key=lambda p:D[n][p])
    # backtrack
    i,p=n,pend; out=[None]*n; skips=[]
    while i>0 or p>0:
        b=B[i][p]
        if b[0]=='skip': skips.append(p-1); p-=1
        else: L=b[1]; out[i-1]=pt[p-L:p]; i-=1; p-=L
    return D[n][pend],pend,out,skips
for it in range(8):
    cost,pend,out,skips=align(key)
    cnt=collections.defaultdict(collections.Counter)
    for c,v in zip(seq,out): cnt[c][v]+=1
    newkey={c:cnt[c].most_common(1)[0][0] for c in cnt}
    print('iter',it,'cost',round(cost,1),'pend',pend,'skips',len(skips))
    if newkey==key: break
    key=newkey
json.dump(key,open(outkey,'w'),indent=0,sort_keys=True)
conf=[(i,rows[i][0],c,v,key[c]) for i,(c,v) in enumerate(zip(seq,out)) if key[c]!=v]
print('conflicts',len(conf)); [print(' ',x) for x in conf]
print('skipped pt chars at',sorted(skips),[pt[s] for s in sorted(skips)])
cur=None; buf=[]
for (ln,c),v in zip(rows,out):
    if ln!=cur:
        if buf: print(cur,' '.join(buf))
        cur=ln; buf=[]
    buf.append(f'{c}={v or "_"}')
print(cur,' '.join(buf))
print('pt end:',pt[pend-20:pend],'|',pt[pend:pend+40])
