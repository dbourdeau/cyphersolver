import re,difflib
P="/Users/bdudout/Documents/cypher/dechiffrements-europe/rusdorf-clm10421/"
def tok(s): return [(t,re.sub(r'[?~]','',t)) for t in re.findall(r'(?:\d|\?(?=\d))+[?~]*(?:\|\d+[?~]*)*',s)]
A={};B={}
pg=None
for l in open(P+"A-v73-77/transcription.txt"):
    m=re.match(r'===== (v\d\d)',l)
    if m: pg=m[1];A[pg]=[];continue
    if not pg or '[folio]' in l or '[date]' in l: continue
    if l.startswith('     ') and 'suite' not in l and 'note de 2' not in l: continue
    l=re.sub(r'^(L\d\d|     \(L08 suite :\))','',l)
    l=re.sub(r'ali 1/11|Ali 5/15 di giuggnio 1622|Ali 8/18 Maio 1622|note de 2 lignes|v75, vers L12-L13','',l)
    A[pg]+=tok(l) if 'Marge' not in l else [('M'+a,b) for a,b in tok(l)]
marg=[]
for l in open(P+"A-v73-77-HD/transcription-B.txt"):
    if l[0]=='#': continue
    pg=l[:3];B.setdefault(pg,[])
    l=re.sub(r'\{date:[^}]*\}|\{fol:[^}]*\}|\(501 r.*$','',l[3:]);l=re.sub(r'^ L\d\d(-\d\d)?','',l)
    t=tok(l)
    if 'marge (appel' in l: marg=t
    else: B[pg]+=t
B['v75']+=[('M'+a,b) for a,b in marg]
def ok(a,b): return b[1] in a[1].split('|') or a[1] in b[1].split('|')
tot=0;eq=0
for pg in A:
    a,b=A[pg],B[pg];n,m=len(a),len(b)
    D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1):
            if i==0 or j==0: D[i][j]=i+j;continue
            s=0 if ok(a[i-1],b[j-1]) else 1.5-difflib.SequenceMatcher(None,a[i-1][1],b[j-1][1]).ratio()/2
            D[i][j]=min(D[i-1][j-1]+s,D[i-1][j]+1,D[i][j-1]+1)
    i,j=n,m;out=[];e=0;c=0
    while i or j:
        if i and j:
            s=0 if ok(a[i-1],b[j-1]) else 1.5-difflib.SequenceMatcher(None,a[i-1][1],b[j-1][1]).ratio()/2
            if abs(D[i][j]-D[i-1][j-1]-s)<1e-9:
                i-=1;j-=1;c+=1
                if s==0:e+=1
                else: out.append(f"A={a[i][0]}  B={b[j][0]}  (apres B: {' '.join(x[0] for x in b[max(0,j-3):j])})")
                continue
        if i and abs(D[i][j]-D[i-1][j]-1)<1e-9: i-=1;c+=1;out.append(f"A={a[i][0]}  B=-  (apres B: {' '.join(x[0] for x in b[max(0,j-3):j])})")
        else: j-=1;c+=1;out.append(f"A=-  B={b[j][0]}  (apres B: {' '.join(x[0] for x in b[max(0,j-3):j])})")
    print(f"\n{pg}: A={n} B={m} positions={c} accord={e} ({100*e/c:.1f} %)")
    for o in out[::-1]: print("  ",o)
    tot+=c;eq+=e
print(f"\nTOTAL positions={tot} accord={eq} ({100*eq/tot:.1f} %)")
