# Étape après succès : clé refaite sur les 34 segments (même procédure) puis déchiffrement en contexte. Python pur.
import os,sys,re,json,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import damasco as d, damasco3 as m
L,nq=d.build_lm(); segs,_=d.parse(); p=7
sc,var,k=m.search(L,segs,p,random.Random(2))
print('cle complete (34 segments) variante',var,'k=',k,'score %.3f'%(sc/len(m.wins(segs,p))))
tb=m.tables()[var]; ALPH='abcdefghijklmnnopqrstuvwxyz'
def dec(seg): return ''.join(chr(97+tb[v-10][k[i%p]]) for i,v in enumerate(seg))
t=open(d.HERE+'TRANSCRIPTION-PROFIL.md',encoding='utf-8').read()
body=t.split('### Page 1')[1].split('## 2')[0]
lines=[mm.group(3) for mm in re.finditer(r'^P([12])-(\d\d)\s+(.*)$',body,re.M)]
s=' '.join(lines); s=re.sub(r'\[[^\]]*\]',' ',s); s=re.sub(r'\d?\?\?','XX',s)
s=re.sub(r'(\d\??|XX)\s+(?=\d|XX)',lambda mm:mm.group(1)+'-',s)
out=[]; pos=0
for mm in re.finditer(r'(?:\d{2}\??|XX)(?:\s*-\s*(?:\d{2}\??|XX))*',s):
    out.append(s[pos:mm.start()]); parts=re.split(r'\s*-\s*',mm.group(0)); txt=[]; idx=0
    for q in parts:
        if q=='XX': txt.append('[?]'); idx+=1
        else:
            v=int(q.rstrip('?')); txt.append(chr(97+tb[v-10][k[idx%p]])); idx+=1
    out.append('['+''.join(txt)+']'); pos=mm.end()
out.append(s[pos:])
res=re.sub(r'\[([^\]]*)\]',lambda mm:'['+mm.group(1)+']',''.join(out)); print(res)
open(d.HERE+'DECHIFFREMENT-BRUT.txt','w').write('Cle (p=7, variante %d) : %s\n\n%s\n'%(var,k,res))
json.dump({'p':p,'var':var,'k':k,'score':sc/len(m.wins(segs,p))},open(d.HERE+'cle-complete.json','w'))
