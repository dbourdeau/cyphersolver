# transcription reglee, decodage, cle, comptes (Wien 159, vues 116-134) ; adapte de batir159.py
import re,os
from collections import Counter
K={}
for l in open('corpus/key-2e1e1485.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],r[4]]
SRC={}
for f in ('L1','L2','L3','L4'):
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^W159_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=re.sub(r'\s*\((appel de la|en regard de la|en tête de|haut de)[^)]*\)','',m[2])
PLACES=[
('116G.2','253?','253','image: 253; ab'),
('116G.6','2?21','221','image: 221; na-ti-on'),
('116G.18','[ajout:...]','[ajout:zwar]','image; clear word'),
('116G.21','[barre:4_6]','[barre:_]','struck number, not legible'),
('116G.m3','2(7/2)7','277','image: 277; gu-t-en'),
('116D.9','alsoeben? man','als aber nach','image and sense; clear words, "als aber nach solche-r lesten unter-re-du-n-g"'),
('116D.m2','20(1/7)','201','image: 201; unter-re-du-n-g'),
('116D.m6','31?0','310','image: 310; hoe-f-li-ke-it'),
('116D.m9','Beschehens?','beschehen','image; clear word'),
('117G.14','2(8/6)2','262','image: an upright figure, and this hand writes 8 as a lying knot; an-ge-fa-n-ge-n'),
('117G.21','Neben','Vmb','image; clear word'),
('117G.22','Neben','Vmb','image; clear word'),
('117D.6','13?6','136','image: 136 under a blot; bei-zu-be-ha-l-te-n'),
('117D.9','lich ...','lich vndthsten?','image; clear word'),
('118G.3','Vorsten?','Sonsten','image; clear word'),
('118G.15','öfters?','vndthgst?','image; clear word'),
('121G.10','ww(0/6)','880','image: 880'),
('122G.16','vhgsten?','ghsten','image; clear word'),
('122G.19','ww0?','880','image: 880'),
('122G.m4','... beÿfueg?.','... beyfüegen','image; clear word'),
('122D.4','dises?','denen?','image; clear word'),
('122D.7','Werkh?','Vortl','image; clear word'),
('122D.m5','wie gemelten?','wie man','image; clear words'),
('123D.17','{1w[barre:000000]} [barre:mill]','{18} [barre:000000 mill]','image: 18, the zeros struck out; plain figure'),
('124G.m1','1(8/0)6','106','image: pale ink; be-de, as on 117 right'),
('120D.8','{3?0000}','{30000}','image; plain figure, 30000 on 120 left'),
('125D.15','mit?','nit','image; clear word'),
('125D.m3','guet? ver-','zu ver-','image; clear word'),
('125D.m4','haben:','geben:','image; clear word'),
('127D.m3','...lo_e?','theorie?','image; clear word'),
('127G.m5','so?','da','image; clear word'),
('127G.m7','{2(4/6)000}','{24000?}','image: 24000 or 25000, plain figure'),
('128D.m0','{39?}','{38}','sheet number, between 37 and 39'),
('129D.2','biss?','vmb','image; clear word'),
('129D.3','fir?','seye','image; clear word'),
('132D.m4','seye?','sein','image; clear word'),
]
used=set()
pg=lambda a,b:[f'{i:03d}{z}' for i in range(a,b+1) for z in 'GD']
DOC=[('24apr1726-116','Report to the Elector, Vienna, 24 April 1726, sheet 31 (last page) to sheet 41 (first page) (images 116 left-134 right); it goes on after image 134',pg(116,134))]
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
