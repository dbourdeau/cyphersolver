import pathlib,collections
H=pathlib.Path(__file__).resolve().parent
C={}
for l in open(H.parent/'copies/F_cipher.tsv',encoding='utf-8'):
    if l[0]!='#': a=l.split('\t'); C[a[0],a[1]]=a[2].split('-')
V=collections.defaultdict(collections.Counter)
for l in open(H/'train_carlos.tsv',encoding='utf-8'):
    if l[0]=='#': continue
    q,r,g=l.rstrip('\n').split('\t'); g=g.split('-'); s=C[q,r]; assert len(g)==len(s),(q,r,len(g),len(s))
    for x,y in zip(s,g):
        if y!='?': V[x][y]+=1
K={}
with open(H/'key_carlos.tsv','w',encoding='utf-8') as f:
    f.write('# sign\tvalue\tvotes\tother votes\n')
    for x in sorted(V):
        m=V[x].most_common(); K[x]=m[0][0]; f.write(f'{x}\t{m[0][0]}\t{m[0][1]}\t{",".join(f"{a}:{b}" for a,b in m[1:])}\n')
flo={c:c for c in 'abcdefghijklmnopqrstuvwxyzñ'}
for p in 'ar bu cx em gz it lw os'.split(): flo[p[0]]=p[1]; flo[p[1]]=p[0]
(H/'keys.py').write_text(f'"""Frozen round 2. FLO = published key of targets/pacheco1926. CAR = votes of build_carlos.py."""\nK={{}}\nK["FLO"]={flo!r}\nK["CAR"]={K!r}\n',encoding='utf-8')
print(len(K),'signs;',sum(sum(c.values()) for c in V.values()),'pairs;',sum(sum(c.values())-max(c.values()) for c in V.values()),'against the majority')
