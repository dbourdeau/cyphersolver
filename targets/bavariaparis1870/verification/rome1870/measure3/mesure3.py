# python3 -I -B mesure3.py ./dp 2000
import re,random,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent;DP=sys.argv[1];N=int(sys.argv[2])
key={int(l.split('\t')[0]):l.split('\t')[1] for l in open(H/'cle-base.tsv',encoding='utf-8') if l[0].isdigit()}
norm=lambda s:re.sub('[^a-zäöü]','',s.lower().replace('ß','ss').replace('j','i').replace('à','a'))
codes=sorted(key);vals=[key[c] for c in codes];pos={c:i for i,c in enumerate(codes)}
rnd=random.Random(20261223);perms=[list(range(len(codes)))]
for _ in range(N):
    p=list(range(len(codes)));rnd.shuffle(p);perms.append(p)
def run(f):
    g=[];T=''
    for l in open(H/f,encoding='utf-8'):
        if l[:2]=='C ':
            d=re.sub('[^0-9?]','',l[2:]);assert len(d)%2==0,(f,l);g+=[d[i:i+2] for i in range(0,len(d),2)]
        elif l[:2]=='T ':T+=norm(l[2:])
    g=[int(x) if re.fullmatch('[1-9][0-9]',x) else None for x in g]
    A=sorted(set(T)|set('abcdefghijklmnopqrstuvwxyzäöü'));S=[];cov=[]
    for p in perms:
        for k in range(90):
            s=[];c=0
            for x in g:
                i=None if x is None else pos.get((x-10+k)%90+10)
                if i is None:s.append(-1)
                elif vals[p[i]]=='-':s.append(-2)
                else:s.append(p[i]);c+=1
            S.append(s);cov.append(c)
    inp=[str(len(vals))]
    for v in vals:
        q=[A.index(ch) for ch in norm(v)];inp.append(' '.join(map(str,[len(q)]+q)))
    inp.append(f'{len(g)} {len(T)} {len(S)}');inp.append(' '.join(str(A.index(c)) for c in T));inp+=[' '.join(map(str,s)) for s in S]
    out=list(map(int,subprocess.run([DP],input='\n'.join(inp),capture_output=True,text=True,check=True).stdout.split()))
    out=[max(0,o) for o in out]
    print(f,'groups',len(g),'letters',len(T),'unreadable',g.count(None))
    return [[(out[m*90+k],cov[m*90+k]) for k in range(90)] for m in range(N+1)]
D={f:run(f) for f in ('v016.txt','v017.txt','v019.txt','v020.txt')}
sh=lambda a,c:a/max(1,c)
def verdict(name,rows):
    a,c=rows[0];w=rows[1:]
    print(f'{name}: {a} of {c} covered, share {sh(a,c):.3f}; controls max {max(x[0] for x in w)} and {max(sh(*x) for x in w):.3f}; at least as good: agreements {sum(x[0]>=a for x in w)}, share {sum(sh(*x)>=sh(a,c) for x in w)} of {N}')
    return sh(a,c)>=.70 and all(x[0]<a and sh(*x)<sh(a,c) for x in w)
add=lambda L:(sum(x[0] for x in L),sum(x[1] for x in L))
for f in D: verdict('  '+f+' k=19',[D[f][m][19] for m in range(N+1)])
print('PRIMARY',('MET' if verdict('pooled k=19',[add([D[f][m][19] for f in D]) for m in range(N+1)]) else 'NOT MET'))
B={f:[max(D[f][m],key=lambda t:(t[0],sh(*t))) for m in range(N+1)] for f in D}
for f in D:
    verdict('  '+f+' free k',B[f]);print('    best (agreements, covered, k):',sorted(((*D[f][0][k],k) for k in range(90)),key=lambda t:(-t[0],t[1]))[:4])
print('SECONDARY',('MET' if verdict('pooled free k',[add([B[f][m] for f in D]) for m in range(N+1)]) else 'NOT MET'))
