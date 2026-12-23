# usage : python3 -I -B mesure2.py piece.txt cle.tsv dp [ntemoins]
# piece.txt : lignes "C <chiffres et ?>" (une par ligne de la minute) et "T <clair>"
import sys,re,random,subprocess
P,K,DP=sys.argv[1:4];N=int(sys.argv[4]) if len(sys.argv)>4 else 2000
key={int(l.split('\t')[0]):l.split('\t')[1] for l in open(K) if l[0].isdigit()}
norm=lambda s:re.sub('[^a-zäöü]','',s.lower().replace('ß','ss').replace('j','i'))
g=[];T=''
for l in open(P):
    if l.startswith('C '):
        d=re.sub(r'[^0-9?]','',l[2:]);g+=[d[i:i+2] for i in range(0,len(d),2)]
    elif l.startswith('T '):T+=norm(l[2:])
g=[int(x) if re.fullmatch('[1-9][0-9]',x) else None for x in g]
A=sorted(set(T)|set('abcdefghijklmnopqrstuvwxyzäöü'));codes=sorted(key);vals=[key[c] for c in codes]
pos={c:i for i,c in enumerate(codes)}
rnd=random.Random(20261222)
perms=[list(range(len(codes)))]
for _ in range(N):
    p=list(range(len(codes)));rnd.shuffle(p);perms.append(p)
seqs=[];cov=[]
for p in perms:
    for k in range(90):
        s=[];c=0
        for x in g:
            i=None if x is None else pos.get((x-10+k)%90+10)
            if i is None:s.append(-1)
            elif vals[p[i]]=='-':s.append(-2)
            else:s.append(p[i]);c+=1
        seqs.append(s);cov.append(c)
inp=[str(len(vals))]
for v in vals:
    q=[A.index(ch) for ch in norm(v)];inp.append(' '.join(map(str,[len(q)]+q)))
inp.append(f'{len(g)} {len(T)} {len(seqs)}');inp.append(' '.join(str(A.index(c)) for c in T))
inp+=[' '.join(map(str,s)) for s in seqs]
out=list(map(int,subprocess.run([DP],input='\n'.join(inp),capture_output=True,text=True,check=True).stdout.split()))
def best(m):
    r=[(out[m*90+k],out[m*90+k]/max(1,cov[m*90+k]),-k) for k in range(90)]
    a,s,k=max(r);return a,s,-k,cov[m*90-k]
o=best(0);w=[best(m) for m in range(1,N+1)]
print('groupes',len(g),'lettres du clair',len(T),'illisibles',g.count(None))
print(f'clé gelée : k={o[2]} accords={o[0]} couverts={o[3]} part={o[1]:.3f} non couverts={len(g)-o[3]}')
top=sorted(((out[k],k) for k in range(90)),reverse=True)[:4];print('4 meilleurs décalages (accords,k)',top)
if N:
    print(f'témoins {N} : accords max {max(x[0] for x in w)} moy {sum(x[0] for x in w)/N:.1f} ; part max {max(x[1] for x in w):.3f} moy {sum(x[1] for x in w)/N:.3f}')
    print('témoins >= observé : accords',sum(x[0]>=o[0] for x in w),'part',sum(x[1]>=o[1] for x in w))
    ok=o[1]>=.80 and all(x[1]<o[1] and x[0]<o[0] for x in w);print('CRITÈRE','ATTEINT' if ok else 'NON ATTEINT')
