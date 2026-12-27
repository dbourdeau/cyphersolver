# transcription reglee, decodage, cle, comptes (Wien 159) ; adapte de batir.py (Wien 154)
import re,os
from collections import Counter
K={}
for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],r[3]]
for l in open('ajouts.tsv',encoding='utf-8').read().splitlines()[1:]:
    n,v,g,b=l.split('\t'); assert n not in K,n; K[n]=[v,g,b]
K['1125']=['umb','D','replaces the published value "von"; proposed in moermann1726b (images 019-054); here [1125]-so-n-s-t, umbsonst']
SRC={}
for f in ('L1','L2','L3','L4','L5','L6'):
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^W159_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=re.sub(r'\s*\((appel de la|en regard de la|en tête de|haut de)[^)]*\)','',m[2])
PLACES=[
('055G.12','6(10/w)','610','sense; gnedigst'),
('056G.m12','5(7/1)','51','sense; ge-ha-l-te-n'),
('065D.6','5(6/8)','56','image: 56'),
('070D.1','5(1/4)','51','sense; pu-n-c-te-n (line before) or tho-r-n'),
('074G.m2','51(7/1)','517','sense; Eur Churf. Drl.'),
('079D.m7','5(1/7)7','517','sense; Eur Churf. Drl.'),
('082G.24','11(0/2)0','1120','image: 1120'),
('082D.13','4(7/6)w?','478','sense; dieselbige'),
('084G.11','35(1/7)','357','sense; ein ander-es la-n-d'),
('090G.18','12(0/6)','120','sense; di-ss-o-lu-ti-on'),
('055G.18','111?2','1112','image: 1112; in teutsch-er sprach'),
('055G.18',' 2w0',' 280','as above'),
('056G.18','A.','A:','image: letter A, not a number'),
('056D.3','2(7/1)7','27','image: 27; con-t-ra-c-ta-t'),
('060G.20','w21 253?','821 253','image: 821 253; nit ab-weichen'),
('062G.20','1w1','181','image: 181; po-ti-s-mu-m'),
('065G.21','_6?','A:','image: a letter A, not a number'),
('068D.m4','wie? 20(2/1)0','wie 280','image: 280; er'),
('068D.m5','verhofft?,','erachtet,','image'),
('071D.10','102 3?4?','1023 A:','image: 1023 and the letter A; both copies split it 102 3'),
('071D.13','[ajout:112?]','[ajout:1121]','image; von'),
('071D.17','[ajout:15?]','[ajout:15]','image: 15; casus fo-ed-e-ri-s'),
('074G.19','221? 5w','222 58','image: last figure of 222 blotted; the word is not explained'),
('079D.m9','1(4/5)3','153','sense; image faint; ver-de-n-c-ke-n'),
('080G.8','[ajout:51?]','[ajout:J: A:]','image: letters, not a number'),
('081G.11','[ajout:167 [barre:_] 75]','[ajout:167 75]','image: mi-t'),
('082G.m6','(7/9)0','90','image: 90; 70 r is meant (ma-r-c-hi-er-en)'),
('084G.7','w?','A:','image: the letter A, not a number'),
('084G.15','20_','20','image: 20; a-us-ge-za-i-ge-t'),
('085G.4','20w','208','image: 208'),
('085G.5','12 137 201 75 132','12 137 201 75 132','image: 137 and 132'),
('085G.6','ww0','880','image: 880'),
('085G.11','21w?','28','image: 28; copy B; la-n-d'),
('085G.21','20?w','208','image: blot on the nought; si-e'),
('085G.22','106 11w','106 118','image: 106'),
('085D.3','51 können','51 können','image: 51 and the word können'),
('085D.9','220w?','228','image: 228'),
('085D.10','23 2w2','23 282','image: 23 282'),
('085D.16','w21','821','image: 821'),
('086G.1','7w3','783','image: 783'),
('086G.2','51 ich','51 ich','image: 51'),
('086G.9','3?13 21w','313 218','image: 313 218'),
('086G.10','w5','85','image: 85'),
('086G.11','1100','1100','image: 1100'),
('086G.13','46w','468','image: 468'),
('086D.4','5_6','56','image: blot between 5 and 6; he-r-vo-r'),
('086D.8','ww0','880','image: 880'),
('086D.9','305','305','image: 305'),
('086D.19','10000','{10000}','ten thousand men, plain figure'),
('086D.21','20w','208','sense; si-e'),
('087G.13','1100','1100','image: 1100'),
('087G.22','203','203','image: 203'),
('087D.m2','1w2','182','image: 182'),
('087D.m3','16(3/1)','161','image: 161 likely; s-ti-pu-li-er-et'),
('087D.1','2w2','282','image: 282'),
('087D.2','ww0','880','image: 880'),
('087D.19','51 1w2','51 182','image: 51 182'),
('087D.21','236','236','image: 236'),
('088G.7','20w','208','image: 208'),
('088G.10','5ww','588','image: 588'),
('088G.m1','175','175','image: 175'),
('088D.4','ww0','880','sense; Pottschafter'),
('088D.21','471?','471','image: 471, last figure written over'),
('089G.15','132','132','image: 132'),
('090G.7','6(0/w)','60','image: 60'),
('090G.7','171','171','image: 171'),
('090G.20','1011','1011 11','image: 11 after 1011, missed by both copies'),
('115G.7','2w0','280','image: 280'),
('115G.8','100w','1008','image: 1008'),
('115G.13','210?','210','image: 210'),
('115G.22','w2','822','image: 822; the first figure of the pair was missed by both copies'),
('115G.m4','ww0','880','copy B places the note otherwise; sense'),
('115D.3','2w0','280','image: 280'),
('115D.6','51 :','51 :','image: 51'),
('115D.16','2w0','280','image: 280')]
used=set()
pg=lambda a,b:[f'{i:03d}{z}' for i in range(a,b+1) for z in 'GD']
DOC=[('24apr1726','Report to the Elector, Vienna, 24 April 1726, sheets 2 to 19 (images 055 left-090 right); the beginning and the end are not here',pg(55,90)),
('115','Two loose pages of a draft to the Elector, no date (image 115)',['115G','115D'])]
D8={'067D.7'}|{f'{i:03d}D.m1' for i in (55,57,59,61,63,65,85,87,89)}|{f'{i:03d}D.m0' for i in (67,69,71,79,81,83)}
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
