import zipfile,re,collections
z=zipfile.ZipFile('pgp/t.zip'); N=[n for n in z.namelist() if n.endswith('.txt')]
fin=str.maketrans('ךםןףץ','כמנפצ'); out=open('ja_pgp.txt','w',encoding='utf8'); k=0;c=0
seen=set()
for n in N:
    t=z.read(n).decode('utf8','replace')
    t=re.sub(r'[\u0591-\u05c7\u0300-\u036f\'"׳״̇]','',t).translate(fin)
    for ln in t.split('\n'):
        w=re.findall('[א-ת]+',ln)
        if len(w)>=2:
            s=' '.join(w)
            if s in seen: continue
            seen.add(s); out.write(s+'\n'); c+=len(s); k+=1
print(len(N),k,c)
