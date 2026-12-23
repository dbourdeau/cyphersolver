import re,json,difflib
P="/Users/bdudout/Documents/cypher/dechiffrements-europe/rusdorf-clm10421/"
src=open(P+"A-v73-77-HD/compare.py").read()
# A : meme lecture que compare.py ; B : relu avec mots clairs pour les series
g={}; exec(src.split("tot=0;eq=0")[0],g)
A=g['A'];ok=g['ok'];tok=g['tok']
NUM=r'(?:\d|\?(?=\d))+[?~]*(?:\|\d+[?~]*)*'
B={};M=[]
for l in open(P+"A-v73-77-HD/transcription-B.txt"):
    if l[0]=='#': continue
    pg=l[:3];B.setdefault(pg,[])
    l=re.sub(r'\{date:[^}]*\}|\{fol:[^}]*\}|\(501 r.*$|\(marge :[^)]*\)','',l[3:]);marge='marge (appel' in l
    l=re.sub(r'^ (L\d\d(-\d\d)?|marge \(appel \+\))','',l)
    ray=False;dst=M if marge else B[pg]
    for m in re.finditer(r'\{raye:|\}|'+NUM+r'|[^\W\d]+|\[\.\.\]',l):
        x=m[0]
        if x=='{raye:': ray=True
        elif x=='}': ray=False
        elif re.match(r'[\d?]',x): dst.append(dict(t=x,n=re.sub(r'[?~]','',x),ray=ray))
        else: dst.append(dict(w=x,ray=ray))
B['v75']+= [dict(w='MARGE',ray=False)]+[dict(d,m=1) for d in M]
out=[];sid=0
for pg in A:
    a=A[pg];full=B[pg];idx=[i for i,x in enumerate(full) if 't' in x]
    b=[(('M' if full[i].get('m') else '')+full[i]['t'],('M' if 0 else '')+full[i]['n']) for i in idx]
    n,m=len(a),len(b);D=[[0]*(m+1) for _ in range(n+1)]
    c=lambda i,j:0 if ok(a[i-1],b[j-1]) else 1.5-difflib.SequenceMatcher(None,a[i-1][1],b[j-1][1]).ratio()/2
    for i in range(n+1):
        for j in range(m+1):
            D[i][j]=i+j if i==0 or j==0 else min(D[i-1][j-1]+c(i,j),D[i-1][j]+1,D[i][j-1]+1)
    i,j=n,m;col=[]
    while i or j:
        if i and j and abs(D[i][j]-D[i-1][j-1]-c(i,j))<1e-9: i-=1;j-=1;col.append((i,j))
        elif i and abs(D[i][j]-D[i-1][j]-1)<1e-9: i-=1;col.append((i,None))
        else: j-=1;col.append((None,j))
    col=col[::-1];last=-1;cur=None
    for i,j in col:
        ta=a[i][0].lstrip('M') if i is not None else None
        if j is not None:
            k=idx[j];new= cur is None or any('w' in x and not x['ray'] for x in full[last+1:k]);last=k
            if new: sid+=1;cur=sid
            if full[k]['ray']: continue
            tb=full[k]['t']
        else: tb=None
        na=a[i][1] if ta else None; nb=full[idx[j]]['n'] if tb else None
        eq=bool(ta and tb and ok(a[i],b[j]) and not('?' in ta and '?' in tb))
        nums=[x for x in (nb,na) if x]
        lettre=all(re.fullmatch(r'\d{1,2}',x.split('|')[0]) and int(x.split('|')[0])<=77 for x in nums[:1])
        out.append(dict(vue=pg,serie=sid,A=ta,B=tb,num=nb or na,alt=None if eq or not(na and nb) else na,accord=eq,lettre=lettre))
json.dump(out,open('positions.json','x'),indent=0,ensure_ascii=False)
L=[o for o in out if o['lettre']];print(len(out),len(L),sum(o['accord'] for o in L),sid)
s={}
for o in out: s.setdefault((o['vue'],o['serie']),[]).append(o)
for k,v in s.items(): print(*k,' '.join((x['num'] if x['accord'] else f"({x['B']}/{x['A']})") for x in v))
