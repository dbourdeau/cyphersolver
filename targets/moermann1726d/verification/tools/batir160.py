# transcription reglee, decodage, cle, comptes (Wien 160) ; adapte de batir.py (Wien 154)
import re,os
from collections import Counter
K={}
for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],r[3]]
for l in open('ajouts.tsv',encoding='utf-8').read().splitlines()[1:]:
    n,v,g,b=l.split('\t'); assert n not in K,n; K[n]=[v,g,b]
SRC={}
for f in ('L1','L2','L3','L4','L5'):
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^W160_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=re.sub(r'\s*\((appel de la|en regard de la|en tête de|haut de)[^)]*\)','',m[2])
PLACES=[
('031G.5','mirn? 167 [barre:75] [ajout:75] 472 15_?','müesse 167 [barre:75] [ajout:75] 472 15','image: the clear word is müesse; mi-t dem-e'),
('031G.22','[ajout:7w1]','[ajout:781]','image; mein-er'),
('031D.4','(2/3)2','22','sense; er-ha-l-te-t'),
('031D.12','[barre:3(7/3)6]','[barre:...]','cancelled'),
('031D.m5','der hund?','der hand','image'),
('031D.m7','12 7? 33','12 33','image: a call mark, not a 7; na-c-h-t ge-be-n'),
('031D.m11','sombahß?','sonderbahr','image'),
('032G.10','w(0/w)5','805','sense; moermann, as two lines below; middle figure written over'),
('032D.19','106?','106','image: 106'),
('033G.10','[ajout:1062?]','[ajout:1062]','image, cramped; spannisch, wanted by friden'),
('033G.15','[marge] [barre:75?] [barre:_1?]','[marge] [barre:...]','cancelled'),
('033G.m2','60?','60','image: 60; vicariat-s'),
('043D.3','3w(0/w)?','388','image: 388; brief'),
('043D.17','1?10','10','image: 10; a-us mi-r'),
('044D.10','20(1/7)','201','sense; p-re-am-bu-lu-m'),
('045G.3','[ajout:4?75]','[ajout:75]','image: 75; de-u-t-lich'),
('045G.22','[ajout:73 670?]','[ajout:73 670]','image: 73 670, written small; heurat-s JKM'),
('045D.16','[ajout:(7/9)0]','[ajout:70]','sense; ve-r-mo-ge-n'),
('046G.m3','vole?','voler','image'),
('048G.2','[barre:70?]','[barre:...]','cancelled'),
('050D.8','1(6/w) [barre:170?]','[barre:18 170]','image: 18 170, one cancelled word, the stroke begins after the 18; 766 is written above it'),
('050G.m4','...? gelange?,','gelange,','image: gelange, first letters cancelled'),
('053D.3','_w0','280','image: ink spot on the first figure; er'),
('053D.4','_60','260','image: ink spot on the first figure; al-hi-er'),
('053D.5','2_2','252','image: ink spot; zu kein-er p-ro-ui-n-z'),
('054D.9','beste','leste','image; copy B'),
('054D.11','20?5','205','image: blot; co-n-s-b-ru-g'),
('055G.12','11w','18','image: 18; le-i-c-h-t'),
('055D.7','11w','18','image: 18; du-r-c-h'),
('055D.8','11w','18','image: 18; mi-c-h'),
('055D.m2','ersuchst? 51','ersuchte 51','image'),
('056G.19','211w','218','image: 218; an-s-ta-n-d'),
('056D.9','2(3/w)2','282','image: 282; po-r-ti-er-et'),
('057D.2','66?7','667','image: 667'),
('057D.21','28?6','286','copy B: 286; ib-er-t-re-f-fe-te'),
('057D.m1','w','{8}','image: the lying knot alone at the head of the sheet; sheet number'),
('057D.m2','...','so mir aber','image'),
('057D.m3','2w?0 165 51 1(7/5)','280 165 51 17','image: 17; er-ma-n-g-le-t'),
('058G.12','1_?','15','image: 15, left standing beside the cancelled word'),
('058G.18','[barre:...]','[barre:...]','cancelled'),
('099D.2','172(6/8)','1726','the date in the margin: 1726'),
('099D.6','(1/5)36','536','image: first figure written over, 1 or 5; frid-en-s'),
('099D.23','(13.','[barre:13.]','pencil number of the draft, not cipher'),
('139G.7','[marge?]','','no marginal sign'),
('139G.19','21?w','218','image: 218; li-s-ta'),
('139D.m1','12.','2.','image: a dotted 2, sheet number'),
('139D.m4','3?9','29','image: 29, number of the draft'),
('199G.3','2?w2','282','image: 282; et'),
('199D.m2','252?','252','image: 252')]
used=set()
pg=lambda a,b:[f'{i:03d}{z}' for i in range(a,b+1) for z in 'GD']
DOC=[('4jan1726','Postscript to the Elector, Vienna, 4 January 1726, sheets 2 and following (images 031 left-033 right); sheet 1 is not here',pg(31,33)),
('7jan1726','Draft no. 9 to the Elector, Vienna, 7 January 1726, with its postscript (images 043 right-058 right), whole',pg(43,58)[1:]),
('9jan1726','The one cipher passage of draft no. 10 to the Elector, 9 January 1726 (image 062 right); the rest of the draft is in clear and is not copied',['062D']),
('12jan1726','Draft no. 13 to the Elector, 12 January 1726, its first pages (images 099 right-100 right); the end is not here',['099D','100G','100D']),
('no29','Two pages of draft no. 29, February 1726 (image 139)',['139G','139D']),
('12mar1726','Two pages of draft no. 40, 12 March 1726 (image 199)',['199G','199D'])]
D8={'032D.m1','032D.m2','033D.2','033D.3','043D.1','043D.m13','043D.m14','045D.m1','045D.m3','047D.m1','047D.m6','049D.m1','051D.m1','053D.m1','055D.m1','057D.m5','057D.8','058D.11','099D.1','099D.2','099D.m4','099D.m6','139D.m1','139D.m4','199D.m1','199D.m7'}
H='# BayHStA, Gesandtschaft Wien 160. {}\n{}\n# L, R: left and right page of the image; m: marginal line.\n'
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
            s=re.sub(r"\[signe d'appel seul[^\]]*\]",'(call mark alone)',s)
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
    f.write('line\tcopy_a\tcopy_b\tsettled\twhy\n'); e=lambda s:re.sub(r'(?<![A-Za-zäöüß])[\dw?_(/)]*[\dw][\dw?_(/)]*(?![A-Za-zäöüß])',lambda m:m[0].replace('w','8'),s.replace('barre:','struck:').replace('ajout:','+').replace('marge','margin'))
    for z,a,b,w in PLACES: f.write('\t'.join([z[:3]+('L' if z[3]=='G' else 'R')+z[4:],e(a),e(SRC['b'].get(z,'(other line)')),e(b),w])+'\n')
