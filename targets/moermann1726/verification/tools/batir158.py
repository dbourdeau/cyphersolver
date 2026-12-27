# transcription reglee, decodage, cle, comptes (Wien 158) ; adapte de batir.py (Wien 154)
import re,os
from collections import Counter
K={}
for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],r[3]]
for l in open('ajouts.tsv',encoding='utf-8').read().splitlines()[1:]:
    n,v,g,b=l.split('\t'); assert n not in K,n; K[n]=[v,g,b]
SRC={}
for f in ('L1','L2','L3','L4','L5','L6'):
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^W158_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=m[2]
PLACES=[('019D.5','10 Vhr','{10} Vhr','a clock hour, plain figure'),
('020G.m5','1(9/4)1','101','image: middle figure overwritten; z-we-y'),
('021D.19','so 252 [marge] (3/w)76 106','[barre:so 252 376 106]','image: lines 19 to 23 are cancelled by an oblique stroke'),
('021D.20','1(3/w)6 2(2/7) 223 51 , wie','[barre:136 22 223 51 , wie]','the same'),
('021D.21','Eur Churfstl Drl [barre:sonderbar]','[barre:Eur Churfstl Drl sonderbar]','the same'),
('021D.22','sowohl wegen seiner:','[barre:sowohl wegen seiner:]','the same'),
('021D.23','als angeregt: 562 [barre:262?]','[barre:als angeregt: 562 262]','the same'),
('021G.m1','w?30','830','image'),
('021G.m2','(5/4)61','561','image'),
('024G.21','ww?0?','880','image; Pottschafter'),
('025D.6','120?','1120','image: 1120; zu ver-he-l-f-fe-n'),
('030D.13','30(5/3)','305','image: 305; in der con-fe-re-n-z'),
('033G.10','2(0/w)0','200','image: two plain noughts; t-ra-c-ta-t'),
('035D.m4','argreiment?','anscheinent?','inserted clear word; image'),
('035D.m5','123 1w 70','123 18 70','image: 18; copy B has 118?; ge-fa-h-r'),
('037G.7','1(1/_)20','120','image: 120; subsi-di-en'),
('037D.4','1_w?','18','image: blot; ent-fe-h-r-ne-t'),
('038G.2','1(1/_)66','1166','image: 1166'),
('042D.m1','11(8/2)1','1181','image: 1181 or 1121; not explained'),
('044G.m1','26(2/5)','265','image: 265; ar-re-s-ti-er-te-n'),
('051D.8','11(5/w)_?','1166','image: written over a cancelled number'),
('056D.21','1?1w2','182','image: 182; pu-n-c-ta'),
('058D.2','10(8/6)2','1062','image not decisive between 1062 and 1082; dem spannisch-en frid-en'),
('058G.22','12?','12','image: 12; sa-c-h'),
('075G.11','46(1/_)','461','image: 461, written over a cancelled number'),
('026G.m3', '67(0/6)', '670', 'the reading common to both copies'),
('027G.13', '106(1/8)', '1061', 'sense; Spanien'),
('036D.11', '11(w/10)', '118', 'the reading common to both copies'),
('054G.20', '1(2/3)7', '127', 'sense; er-fo-r-der-nu-s'),
('054D.17', '22(3/w)', '223', 'sense; ve-s-tu-n-ge-n'),
('056D.9', '(2/3)02', '202', 'sense; s-c-h-ri-f-f-t-lich'),
('058G.m8', '13(7/9)', '137', 'the reading common to both copies'),
('058G.1', '2(7/4)2', '242', 'image: 242; without value; 172 ne may be meant (ih-ne-n)'),
('058D.17', '1(6/w)6', '166', 'sense; me-na-gi-er-n')]
used=set()
pg=lambda a,b:[f'{i:03d}{z}' for i in range(a,b+1) for z in 'GD']
DOC=[('24mar1726','Draft to the Elector, Vienna, 24 March 1726 (images 019 right-046 right)',['019D']+pg(20,46)),
('27mar1726','Postscript to the Elector, Vienna, 27 March 1726 (images 051 right-066 left)',['051D']+pg(52,65)+['066G']),
('29mar1726','Postscript to the Elector, Vienna, 29 March 1726 (images 074 right-075 left)',['074D','075G'])]
D8={f'{i:03d}D.m1' for i in (21,23,25,27,29,31,33,35,37,39,41,43,45,51,53,55,57,59,61,63,65)}|{'019D.10','019D.11','019D.m5','020G.m2','027D.14','040G.13','046D.19','051D.m2','058G.5','061G.20','065G.14','065G.15','074D.m2','075G.16'}
H='# BayHStA, Gesandtschaft Wien 158. {}\n{}\n# L, R: left and right page of the image; m: marginal line.\n'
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
