import sys,importlib.util,collections
sp=importlib.util.spec_from_file_location('cle',sys.argv[1]); C=importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
seen=collections.defaultdict(collections.Counter); t=None; ok=n=0; bad=[]
def al(a,b):
    # alignement a (liste nombres décodés) / b glose
    m,k=len(a),len(b); D=[[0]*(k+1) for _ in range(m+1)]
    for i in range(m+1): D[i][0]=i
    for j in range(k+1): D[0][j]=j
    for i in range(1,m+1):
        for j in range(1,k+1): D[i][j]=min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(a[i-1]!=b[j-1]))
    i,j=m,k; r=[]
    while i and j:
        if D[i][j]==D[i-1][j-1]+(a[i-1]!=b[j-1]): r.append((i-1,j-1)); i-=1;j-=1
        elif D[i][j]==D[i-1][j]+1: i-=1
        else: j-=1
    return r
codes={}
one=lambda c:C.norm(c) or c
for l in open(sys.argv[2],encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    v,nums,g,*_=l.rstrip('\n').split('|')
    seq=[]
    for x in map(int,nums.split()):
        if x in C.IDX: t=C.IDX[x]
        elif x>64 or x==6: codes.setdefault(x,[]).append(g)
        else: seq.append((t,x))
    if not seq: continue
    d=''.join(C.S[a].get(b,'#') for a,b in seq)
    if '[' in g: print('écartée',v,nums,d); continue
    if C.norm(d)!=C.norm(g): bad.append((v,nums,d,g))
    # glose double réduite: aligner sur lettres simples non réduites
    ga=[one(c) for c in g.lower() if one(c)]
    da=[one(c) for c in d]
    for i,j in al(da,ga):
        seen[seq[i]][ga[j]]+=1
print('non conformes',len(bad)); [print(' ',b) for b in bad]
rows=[]
for T in ('I','II','III'):
    for k,vv in sorted(C.S[T].items()):
        c=seen.get((T,k)); e=C.norm(vv) if vv!='?' else '?'
        st='o' if vv=='?' else ('g' if c and c.most_common(1)[0][0]==e else ('CONFLIT' if c else 's'))
        rows.append((T,k,vv,st,' '.join(f'{a}x{b}' for a,b in c.most_common()) if c else ''))
with open(sys.argv[3],'x',encoding='utf8') as f:
    f.write('# Clé 1645 (TKUA 261575, v007-v022). g = donnée par une glose ; s = déduite de la suite régulière ; o = ouverte\n# Indices : 8,9,10 -> I ; 11,12,13 -> II ; 62,63,64 -> III\ntable\tnumber\tvalue\tsource\tgloss_letters_normalised\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
    for k in sorted(codes): f.write(f'code\t{k}\t{"; ".join(dict.fromkeys(codes[k]))}\tg\t\n')
print(collections.Counter(r[3] for r in rows)); [print(r) for r in rows if r[3]=='CONFLIT']
