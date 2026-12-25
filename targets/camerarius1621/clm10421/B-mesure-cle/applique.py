import json,re,collections
E=json.load(open('cle-etendue.json'));K=E['lettres'];C=E['codes']
t=open('../A-v73-77/transcription.txt').read(); t=t[t.index('===== v73'):]
page=line='';out=[];n=collections.Counter();u=collections.Counter();uc=collections.Counter();kc=collections.Counter()
# blocs [..] pouvant courir sur deux lignes
marks=[(m.start(),m.group(1)) for m in re.finditer(r'===== (v\d+)',t)];ls=[(m.start(),m.group(1)) for m in re.finditer(r'\n(L\d+)',t)]
last=lambda a,p:([x for q,x in a if q<=p] or ['?'])[-1]
for m in re.finditer(r'\[([^\]]*\d[^\]]*)\]',t):
    if 'folio' in m.group(1): continue
    s=re.sub(r'\nL\d+','',m.group(1)); s=re.sub(r'\([^)]*\)','',s); r=[]
    for tok in re.split(r'[,\s]+',s):
        d=re.findall(r'\d+',tok)
        if not d: continue
        a=d[0]; dou=bool(re.search(r'[?|~]',tok)) 
        if len(a)<=2 and int(a)<=77:
            n['pos']+=1; n['net']+=not dou
            if a in K: n['couv']+=1; n['couv_net']+=not dou; r.append(K[a]+('?' if dou else ''))
            else: u[a]+=1; r.append('‹'+a+'›')
        else:
            n['codes']+=1
            if a in C: n['codes_connus']+=1; kc[a]+=1; r.append('{'+C[a][0]+'}')
            else: uc[a]+=1; r.append('{'+a+'}')
    out.append(last(marks,m.start())+' '+last(ls,m.start())+'\t'+' '.join(s.split())+'\t'+''.join(r))
h='# sortie brute de cle-etendue.json sur A-v73-77/transcription.txt ; NON relue ; ce n est pas une lecture annoncee\n'
open('sortie-brute-v73-77.tsv','x').write(h+'\n'.join(out)+'\n')
print(dict(n),u.most_common(),kc,uc); print('\n'.join(out))
