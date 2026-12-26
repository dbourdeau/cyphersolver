# transcription reglee, decodage, cle, comptes (Wien 159, vues 168-174) ; adapte de batir159d_ext.py
import re,os
from collections import Counter
K={}
for l in open('corpus/key-8798388c.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],r[4]]
SRC={}
for f in ('L1','L2'):
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^W159_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=re.sub(r'\s*\((appel de la|en regard de la|en tête de|haut de)[^)]*\)','',m[2])
PLACES=[
('168D.2','Chrl drlt?','Churfl drlt','image; clear abbreviation'),
('168D.3','ghstem?','vnthgstem','image; clear abbreviation'),
('168D.5','S?. Daß','§. Was','image: a sign for paragraph, then the quoted beginning "Was aber p."; clear word'),
('168D.11','sachen sich?','sach sich','image; clear words'),
('168D.15','ghst?','vnthgst','image; clear abbreviation'),
('168D.m1','26 Aprils 1726.','{26} Aprils {1726.}','archive note, date'),
('169G.11','nach Selbem','noch Selbem','copy B; clear word'),
('169G.19','schweitzen?','schwizen','copy B, image; clear word'),
('169G.m1','10?w2','1082','image: the 0 is under a blot; 1082 also in the struck words of line 14'),
('169G.m3','...','ware?','copy B; clear word'),
('169D.11','4?6w','468','image: the 4 is written over another sign'),
('169D.12','1061? und','1061 und','image: struck'),
('169D.m2','2w?0','280','image: 280, with the knot in the middle; copy B 28(0/8)'),
('170D.m1','heuut?','heunt','image; clear word'),
('170D.22','hierauß?','hierauf?','copy B; struck'),
('171G.5','nächstens','nächners','copy B, image; clear word'),
('171G.m1','...uertrags?','freundschafts?','copy B; clear word, stays doubtful'),
('171D.m2','habs?','habe;','image; clear word'),
('171D.m4','iezigen?','iezigen','image; clear word'),
('171D.7','Ihne?','Ihne','image; clear word'),
('171D.19','lehst?','vnthgst','image; clear abbreviation'),
('171D.25','1000','{1000}','plain figure'),
('171D.26','10000 und fur 1000','{10000} und fur {1000}','plain figures'),
('171D.27','30000','{30000}','plain figure'),
('171D.28','pfleget?','pfleget','image; clear word'),
('172G.6','lehst? nit umbs?','vnthgst nit mass','image; clear words'),
('172G.14','vorerwehnten?','vorerwehntem','image; clear word'),
('172G.26','35?','35','image'),
('172D.m1','3','{3}','sheet number'),
('172D.1','2(0/w)','20','copy B, image'),
('173G.1','lehst?','vnthgst','image; clear abbreviation'),
('173G.3','2(0/8)','20','image: a small closed ring, not the lying knot; doubtful in both copies; the sense (i-ud as on 172 left) goes the same way'),
('173G.17','etwoen?','etwan','copy B; clear word'),
('173D.6','lehst?','vnthgst','image; clear abbreviation'),
('174G.10','lehst?','vnthgst','image; clear abbreviation'),
('174G.26','mir? melden könne. Wienn den 26 april 726','mir melden könne. Wienn den {26} april {726}','image; date'),
]
used=set()
pg=lambda a,b:[f'{i:03d}{z}' for i in range(a,b+1) for z in 'GD']
DOC=[('26apr1726','Postscript to the Elector, Vienna, 26 April 1726 (images 168 right-174 left; 168 left is blank)',['168D']+pg(169,173)+['174G'])]
D8=set()
H='# BayHStA, Gesandtschaft Wien 159. {}\n{}\n# L, R: left and right page of the image; m: marginal line.\n'
S1='# Settled from two blind copies; the lying knot is written 8. [+ ...] inserted, [struck: ...] cancelled, [margin] sign for the marginal text, {n} date, sheet number or plain figure, not cipher.'
S2='# Unedited output of the key. "clear text", {value} grade D, <number> without value; syllables are parted by spaces.'
T=re.compile(r'\{[^}]*\}|\[struck:[^\]]*\]|\[\+|\]|(?<![\w])\d+|[^\s\]\[{]+|\[[^\]]*\]')
occ=Counter(); COM=[]; un=Counter(); DOUT=[]
for name,t,pages in DOC:
    F=[];G=[];c=Counter()
    for p in pages:
        ks=[k for k in SRC['a'] if k.startswith(p+'.')]
        im='# image '+p[:3]+(' left' if p[3]=='G' else ' right'); F+=['',im];G+=['',im]
        for k in ks:
            s=SRC['a'][k]
            for i,(z,a,b,_) in enumerate(PLACES):
                if z==k:
                    a=a if a in s else a.replace('w','8'); assert a in s,(z,a,s); s=s.replace(a,b,1); used.add(i)
            s=re.sub(r'\s#\s.*$','',s)
            for _ in range(2): s=re.sub(r'\[ajout:\[barre:([^\]]*)\]\]',r'[barre:\1]',s)
            s=s.replace('[barre:','[struck:').replace('[ajout:','[+').replace('[marge]','[margin]').replace('[marge?]','[margin]').replace(',,','=')
            if k in D8: s=re.sub(r'(?<!\w)([\dw]+)(?!\d)',lambda m:'{'+m[1].replace('w','8')+'}',s) if re.search(r'\d|^w$',s) else s
            s=re.sub(r'(?<![\w{])([\dw?]*\d[\dw?]*)(?=[\]\s.,;:=]|$)',lambda m:m[1].replace('w','8').replace('?',''),s); s=re.sub(r'(?<!\w)www?(?!\w)',lambda m:m[0].replace('w','8'),s)
            q=re.sub(r'\[struck:[^\]]*\]','',s)
            if re.search(r'\d[?(/_]|[(/_]\d|\d_',q): DOUT.append((k,s))
            lab=k[:3]+('L' if k[3]=='G' else 'R')+k[4:]; F.append(lab+': '+s.strip())
            o=[];cur=[]
            for x in T.findall(s):
                m=re.match(r'^(\d+)$',x.strip('.,;:?'))
                if m and not x.startswith('{'):
                    n=m[1]; occ[n]+=1
                    if cur: o.append('"'+' '.join(cur)+'"'); cur=[]
                    if n not in K: o.append(f'<{n}>'); c['open']+=1; un[n]+=1
                    elif K[n][1]=='D': o.append('{'+K[n][0]+'}'); c['D']+=1
                    else: o.append(K[n][0].replace(' ','_')); c['sure']+=1
                elif x.startswith('[struck'): pass
                elif x not in('[+',']') and x.strip('.,;:'): cur.append(x.replace('[+','').strip('{}'))
            if cur: o.append('"'+' '.join(cur)+'"')
            G.append(lab+': '+' '.join(o))
    open(f'fige/{name}.txt','w',encoding='utf-8').write(H.format(t,S1)+'\n'.join(F)+'\n'); open(f'decode/{name}.txt','w',encoding='utf-8').write(H.format(t,S2)+'\n'.join(G)+'\n')
    COM.append(f'{name}: {sum(c.values())} numbers, {c["sure"]} published or glossed value, {c["D"]} grade D, {c["open"]} open')
COM.append(f'distinct numbers {len(occ)}; without value {dict(un)}')
open('COMPTES-nombres.txt','w').write('\n'.join(COM)+'\n'); print('\n'.join(COM)); print('unused',[PLACES[i][0] for i in range(len(PLACES)) if i not in used]); print('douteux',DOUT)
with open('key.tsv','w',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tplaces_here\tbasis\n')
    for n in sorted(K,key=int): f.write('\t'.join([n,K[n][0],K[n][1],str(occ[n]),K[n][2]])+'\n')
print(len(K),Counter(v[1] for v in K.values()))
with open('settled-places.tsv','w',encoding='utf-8') as f:
    f.write('line\tcopy_a\tcopy_b\tsettled\twhy\n'); e=lambda s:s.replace('barre:','struck:').replace('ajout:','+').replace('marge','margin').replace('w','8') if re.search(r'\d',s) else s
    for z,a,b,w in PLACES: f.write('\t'.join([z[:3]+('L' if z[3]=='G' else 'R')+z[4:],e(a),e(SRC['b'].get(z,'(other line)')),e(b),w])+'\n')
