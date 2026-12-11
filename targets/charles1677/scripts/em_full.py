import sys,json,collections,re
W=sys.argv[1]; key=json.load(open(sys.argv[2])); outkey=sys.argv[3]
def norm(s): s=s.lower().replace('v','u').replace('j','i'); return re.sub('[^a-z]','',s)
slip={l.split('\t')[0]:norm(l.rstrip('\n').split('\t')[1]) for l in open(W+'/slip_full.txt') if not l.startswith('#')}
segs=collections.OrderedDict()
for l in open(W+'/cipher_v2.tsv'):
    if l.startswith('#'): continue
    s,ln,g=l.rstrip('\n').split('\t')
    if s=='P8a': continue
    segs.setdefault(s,[]); segs[s]+=[(ln,x.rstrip('?')) for x in g.split('.')]
INF=1e9
def align(seq,pt,key):
    n=len(seq); m=len(pt)
    D=[[INF]*(m+1) for _ in range(n+1)]; B=[[None]*(m+1) for _ in range(n+1)]; D[0][0]=0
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
                cost=(0 if key[c]==s else 2.0) if c in key else 0.6+(0.4 if L==0 else 0)+(0.2 if L==3 else 0)+(0.6 if L==4 else 0)
                if d+cost<D[i+1][p+L]: D[i+1][p+L]=d+cost; B[i+1][p+L]=('code',L)
    i,p=n,m; out=[None]*n; sk=[]
    while i>0 or p>0:
        b=B[i][p]
        if b[0]=='skip': sk.append(p-1); p-=1
        else: L=b[1]; out[i-1]=pt[p-L:p]; i-=1; p-=L
    return D[n][m],out,sk
for it in range(8):
    res={}
    cnt=collections.defaultdict(collections.Counter)
    for s,rows in segs.items():
        seq=[c for _,c in rows]; cost,out,sk=align(seq,slip[s],key); res[s]=(cost,out,sk)
        for c,v in zip(seq,out): cnt[c][v]+=1
    nk={c:cnt[c].most_common(1)[0][0] for c in cnt}
    print('iter',it,'cost',round(sum(r[0] for r in res.values()),1))
    if nk==key: break
    key=nk
json.dump(key,open(outkey,'w'),indent=0,sort_keys=True)
with open(W+'/alignment_full.tsv','w') as f:
    f.write('# seg\tline\tcode\tvalue\tkey_value\tflag\n')
    for s,rows in segs.items():
        cost,out,sk=res[s]
        for (ln,c),v in zip(rows,out):
            f.write(f'{s}\t{ln}\t{c}\t{v}\t{key[c]}\t{"CONFLICT" if key[c]!=v else ""}\n')
        print(s,'skips',[slip[s][x] for x in sorted(sk)],'|',' '.join(f'{c}={v or "_"}' for (ln,c),v in zip(rows,out)) if s!='P1' else '')
conf=collections.Counter()
for l in open(W+'/alignment_full.tsv'):
    if 'CONFLICT' in l: print('  conflict',l.strip())
print('codes',len(key),'nulls',[c for c in key if key[c]==''])
