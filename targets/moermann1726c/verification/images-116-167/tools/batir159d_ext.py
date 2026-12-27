# transcription reglee, decodage, cle, comptes (Wien 159, vues 116-134) ; adapte de batir159.py
import re,os
from collections import Counter
K={}
for l in open('corpus/key-2e1e1485.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],r[4]]
SRC={}
for f in ('L5','L6','L7','L8','L9','L10'):
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^W159_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=re.sub(r'\s*\((appel de la|en regard de la|en tête de|haut de)[^)]*\)','',m[2])
PLACES=[
('135G.5','Vlmissen? process?','Vlmischen? process?','image; clear word'),
('136G.21','5 [barre','{5} [barre','plain figure'),
('136D.5','anfiehrten?','versicherten?','copy B; clear word'),
('136D.14','w millionen','{8} millionen','plain figure'),
('137G.18','60000','{60000}','plain figure'),
('137G.21','40000','{40000}','plain figure'),
('137G.22','ausschaffen?','anschaffen','copy B; clear word'),
('140D.m1','vnd auch ich hierin? falls alhier','[barre:vnd auch ich hierinfalls alhier]','image: two long strokes cross the four lines'),
('140D.m2','w27 habe: wie man','[barre:827 habe: wie man]','image: struck with the lines around it'),
('140D.m3','[barre:da] alhier auch etwas','[barre:da alhier auch etwas]','image: struck'),
('140D.m4','wüste','[barre:wüste]','image: struck'),
('140D.m5','[barre:46w 10?30]','[barre:46w 1030]','image: struck'),
('140D.m7','...? der? h. ch. 46w','churfl: drl: H: A: 46w','image; clear abbreviations'),
('140D.m8','10?3(9/0) ...','1030 geraume','image and sense: 1030, the last figure touches a stroke; der Saint-Saphorin'),
('140D.m9','25(8/2) w10 sicher?','252 w10 sich be=','image: 252 under a blot; zu münchen sich be-fund:'),
('140D.m10','kunfft?: [barre:...] vnd?','fund: [barre:und]','image; clear word'),
('141D.12','[ajout:51]','[ajout:51]','image: 51 between two pairs of strokes, a sign of insertion that copy B took for 11; ui-si-te-n'),
('141D.m1','zutwed?','zu tisch','image; clear word'),
('142D.m1','nach vermögen','nach verlangen?','copy B; clear word'),
('147D.m1','die Cis...tische?','die Cifhuentische','copy B, image; clear word'),
('148D.m0','{4w}','{48}','sheet number'),
('150D.9','5 millionen','{5} millionen','plain figure'),
('151G.3','Cis...tisch?','Cifhuentisch','copy B; clear word'),
('151D.7','17 Apri?','{17} elapsi','copy B; clear word, plain figure'),
('152D.17','der Jubellen?','die Jubellen','copy B; clear word'),
('155G.22','60?','60','image: 60 under a blot; eine-s heurat'),
('156G.m3','der Zweit?: soge"','der Zweite: soge"','image; clear word'),
('157D.7','beysicht?','beyhilf','copy B; clear word'),
('163D.9','24. April 1726','{24.} April {1726}','date'),
('164D.m1','24 Aprill 1726.','{24} Aprils {1726}','archive note, date'),
('165G.11','[ajout:baderie?] [barre:patrie?]','[ajout:batterie] [barre:...]','copy B; clear word'),
('166G.17','24 april 1726','{24} april {1726}','date'),
('166D.14','pred?=','prae=','image; clear word'),
('166D.15','tension?','tension','image; clear word'),
('166D.18','507?','507','image: struck'),
('166D.19','2w?0','280','image: struck'),
('166D.m1','25 April, 1726.','{25} April, {1726.}','archive note, date'),
('167G.3','_0_ 1121?','400? 1121','image: blotted out'),
('167G.14','hierumen?','hieruon','image; clear word'),
('167D.3','3?0','30','image: 30, the 3 begins with a small loop as in 352 on 166 right; si-e'),
('167D.14','25 April 1726','{25} April {1726}','date'),
]
used=set()
pg=lambda a,b:[f'{i:03d}{z}' for i in range(a,b+1) for z in 'GD']
DOC=[('24apr1726-135','Report to the Elector, Vienna, 24 April 1726, sheet 41 (second page) to sheet 55, its end, and a postscript of the same day (images 135 left-166 left; 164 left is blank)',pg(135,165)+['166G']),('25apr1726','Postscript to the Elector, Vienna, 25 April 1726 (images 166 right-167 right)',['166D','167G','167D'])]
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
open('COMPTES-nombres-ext.txt','w').write('\n'.join(COM)+'\n'); print('\n'.join(COM)); print('unused',[PLACES[i][0] for i in range(len(PLACES)) if i not in used]); print('douteux',DOUT)
with open('key-ext.tsv','w',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tplaces_here\tbasis\n')
    for n in sorted(K,key=int): f.write('\t'.join([n,K[n][0],K[n][1],str(occ[n]),K[n][2]])+'\n')
print(len(K),Counter(v[1] for v in K.values()))
with open('settled-places-ext.tsv','w',encoding='utf-8') as f:
    f.write('line\tcopy_a\tcopy_b\tsettled\twhy\n'); e=lambda s:s.replace('barre:','struck:').replace('ajout:','+').replace('marge','margin').replace('w','8') if re.search(r'\d',s) else s
    for z,a,b,w in PLACES: f.write('\t'.join([z[:3]+('L' if z[3]=='G' else 'R')+z[4:],e(a),e(SRC['b'].get(z,'(other line)')),e(b),w])+'\n')
