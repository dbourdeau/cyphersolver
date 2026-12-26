# transcription reglee, decodage, cle, comptes (Wien 159, vues 091-114) ; adapte de batir159.py
import re,os
from collections import Counter
K={}
for l in open('corpus/key-b823cbe3.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],r[4]]
for l in open('ajouts.tsv',encoding='utf-8').read().splitlines()[1:]:
    n,v,g,b=l.split('\t'); assert n not in K,n; K[n]=[v,g,b]
SRC={}
for f in ('L1','L2','L3','L4'):
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^W159_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=re.sub(r'\s*\((appel de la|en regard de la|en tête de|haut de)[^)]*\)','',m[2])
PLACES=[
('096D.m17','[barre:__] bereits','[barre:__] bereits','image: 167 75 51; the third number (en) does not fit "mit"'),
('097G.1','6(6/0)','60','image: 60; richti-ge-s'),
('097D.6','[ajout:in? ...] gdsten ... rhleist?','[ajout:in dero] gdsten rescript','image; clear words'),
('097D.7','beweis? clagen?','vom {16} elapsi','image; 16 is a date, copy B has it as a number'),
('099D.m4','angenem? seine?','angenem sein','image; clear words'),
('100G.15','2(3/0)w','238','image: 238; schu-ze-n'),
('104G.3','[barre:2]7','[barre:27]','image: both figures struck out'),
('108G.m6','so?','so','image; clear word'),
('108G.m7','derselbigen?','voriger','image; clear word'),
('108D.m0','{2w}','{28}','sheet number'),
('109G.8','2(0/w)w','288','image: 288, two knots'),
('109D.14','0? od','O: od','image: a letter O, not a number'),
('110G.m7','[ajout:171?]','[ajout:171]','image: 171; copy B 17'),
('110D.1','warumen','woruon','image; clear word'),
('110D.13','10(1/7)','107','sense; z-wi-sche-n'),
('110D.m6','seinen? courrier?','seinen courrier','image; clear words'),
('110D.m18','2(0/8)0','200','image: 200; t-ra-c-ta-t'),
('110D.m24','eyfrig...','eyfriger','image; clear word'),
('112D.12','27(6/8)','276','image and sense; kein-em'),
('113G.10','5(1/7)7','507','image: 507 after two insertion strokes; copy B took the strokes for 11'),
]
used=set()
pg=lambda a,b:[f'{i:03d}{z}' for i in range(a,b+1) for z in 'GD']
DOC=[('24apr1726-091','Report to the Elector, Vienna, 24 April 1726, sheets 19 (last page) to 31 (first page) (images 091 left-114 right); it goes on on image 115',[p for p in pg(91,114) if p!='098G'])]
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
