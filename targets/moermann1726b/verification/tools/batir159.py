# transcription reglee, decodage, cle, comptes (Wien 159, vues 019-054) ; adapte de batir158.py
import re
from collections import Counter
K={}
for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],r[3]]
for l in open('ajouts.tsv',encoding='utf-8').read().splitlines()[1:]:
    n,v,g,b=l.split('\t'); assert n not in K or n=='1125',n; K[n]=[v,g,b]
SRC={}
for i in range(1,7):
    for z in 'ab':
        for l in open(f'copies/L{i}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^W159_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=m[2]
PLACES=[('020G.1','müssen?','massen','clear word; image'),
('021G.7','[ajout:13]','[ajout:13]','image: two insertion ticks, then 13; copy B has 1113'),
('021D.17','[ajout:610?]','[ajout:61]','image: 61 and a point; mi-t aller'),
('022G.7','Ob?','Ob','a capital sign, "Ob" or "A"; image; the same sign at 024L.1, 024L.12, 028L.g15, 037R.1, 053R.7, 054R.4'),
('022G.20','[ajout:w21] [ajout:müßte? eine?]','[ajout:müegste?]','image: 821 belongs to the marginal line m9'),
('022G.15','10?w2','1082','image: blot'),
('022G.m1','[marge] f? 165? 50w 277','[marge] 165 58 277','image: 58; ma-ss-en'),
('022G.m8','ww?0?','880','image: the last figure written over'),
('022G.m9','10w2 1122','1082 [ajout:821] 1122','image: 821 inserted before 1122'),
('022G.m10','0?','','image: struck'),
('022D.10','27(7/4) 10?62','277 1062','image'),
('023D.1','9?','9','image: a sign like 9, also at 020R.5 and 021L.19'),
('023D.4','w?0','30','image: open first loop; as at 049R.20 and 049R.22'),
('023D.4','1(3/7)1','131','the reading common to both copies'),
('023D.m1','B?','{3}','sheet number'),
('023G.4','20?2','202','the reading common to both copies'),
('024D.17','[marge]','1120','written in the margin before the line; copy A has it as a marginal line'),
('024D.m1','1120','','moved to line 17'),
('025G.1','11w?','118','image'),
('026D.6','(3/w)0','30','sense; ib-er-e-il-en'),
('038D.26','7(0/6)','70','sense; du-r-c-h'),
('027G.g24','1?w','18','the reading common to both copies'),
('027G.d15','hern?','hie-','clear word, hie-sige; image'),
('027G.d16','seige?','sige','the same'),
('028D.g2','ohngehebung?','massgebung','clear word; image'),
('028D.g8','w10?','810','image'),
('028D.g11','www?','888','image: three knots'),
('037D.1','8(6/8)','Ob','image: the clear sign "Ob"; copy B has it cancelled'),
('037D.2','11?67','1167','image'),
('038G.26','0?','','a round sign, not a number'),
('038D.26','1?w','18','the reading common to both copies'),
('042D.20','103?0','1030','the reading common to both copies'),
('043D.13','56?1','561','image'),
('043D.m1','12?.','{2}','sheet number'),
('048D.11','1?030?','280','image: written over a cancelled number; er spannisch-e minister'),
('049D.17','[ajout:156?]','[ajout:150]','image: 150; ca-t-ho-li-sche-r'),
('049D.18','213','213','image; copy B has 218'),
('049D.20','[ajout:30]','[ajout:30]','image; copy B has 80'),
('049D.22','30','30','image; copy B has 80'),
('053D.4','6ten','{6}ten','date'),
('054G.16','472','376 472','376 stands in the margin before the line'),
('054G.m3','376','','moved to line 16'),
('054G.19','27','27','image; na-c-h-t written na-c-t; copy B has 217?'),
('054D.12','27','27','image; ex-t-ra-c-t; copy B has 217?')]
used=set(); P=lambda s:s.split()
DOC=[('06apr1726','Draft to the Elector, Vienna, 6 April 1726, whole (images 019 right-028 right). Lines 026R.11-026R.21 and 027L.d1-027L.d2 are cancelled by an oblique stroke',P('019D 020G 020D 021G 021D 022G 022D 023G 023D 024G 024D 025G 025D 026G 026D 027G 027D 028G 028D')),
('13apr1726','Draft to the Elector, Vienna, 13 April 1726, whole (images 036 right-039 left)',P('036D 037G 037D 038G 038D 039G')),
('24apr1726-sheet1','Draft to the Elector, Vienna, 24 April 1726, sheet 1 only (images 053 right-054 right); it goes on to image 090',P('053D 054G 054D')),
('apr1726-pages','Single pages of other drafts to the Elector, 10 April (033 left, 034 left), 17 April (042 right, 043 right, 049 right, 050 left) and 20 April 1726 (047 right-048 right)',P('033G 034G 042D 043D 049D 050G 047D 048G 048D'))]
D8=set('019D.m3 021D.m1 025D.m1 027D.g1 027D.d10 027D.d11 034G.9 034G.10 038D.m1 039G.3 047D.m1 048G.d20 049D.m1 050G.d14 053D.m7'.split())
H='# BayHStA, Gesandtschaft Wien 159. {}\n{}\n# L, R: left and right page of the image; m: marginal line; g, d: left and right column of a page in two columns.\n'
S1='# Settled from two blind copies; the lying knot is written 8. [+ ...] inserted, [struck: ...] cancelled, [margin] sign for the marginal text, {n} date or sheet number, not cipher.'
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
                if z==k: assert a in s,(z,a,s); s=s.replace(a,b,1); used.add(i)
            if not s.strip(): continue
            s=re.sub(r'\s#\s.*$','',s)
            s=re.sub(r'\[ajout:([^\[\]]*) \[marge\]\]',r'[ajout:\1] [marge]',s); s=re.sub(r'\[barre:\[marge\] ',r'[barre:',s)
            for _ in range(2): s=re.sub(r'\[ajout:\[barre:([^\]]*)\]\]',r'[barre:\1]',s)
            s=re.sub(r'\[ajout:\[barre:([^\]]*)\] ([^\]]*)\]',r'[barre:\1] [ajout:\2]',s)
            s=s.replace('[barre:','[struck:').replace('[ajout:','[+').replace('[marge]','[margin]')
            if k in D8: s=re.sub(r'(?<!\w)(\d+)\??',r'{\1}',s)
            s=re.sub(r'(?<![\w{])([\dw?]*\d[\dw?]*)(?=[\]\s.,;:=]|$)',lambda m:m[1].replace('w','8').replace('?',''),s); s=re.sub(r'(?<!\w)www?(?!\w)',lambda m:m[0].replace('w','8'),s)
            q=re.sub(r'\[struck:[^\]]*\]','',s)
            if re.search(r'\d[?(/_]|[(/_]\d|\d_|\dw|w\d',q): DOUT.append((k,s))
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
new=[n for n in K if K[n][1]=='D' and occ[n]]; COM.append('grade D values used here: '+', '.join(f'{n} {K[n][0]} ({occ[n]})' for n in sorted(new,key=int)))
open('COMPTES-nombres.txt','w').write('\n'.join(COM)+'\n'); print('\n'.join(COM)); print('unused',[PLACES[i][0] for i in range(len(PLACES)) if i not in used]); print('douteux',DOUT)
with open('key.tsv','w',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tplaces_here\tbasis\n')
    for n in sorted(K,key=int): f.write('\t'.join([n,K[n][0],K[n][1],str(occ[n]),K[n][2]])+'\n')
print(len(K),Counter(v[1] for v in K.values()))
with open('settled-places.tsv','w',encoding='utf-8') as f:
    f.write('line\tcopy_a\tcopy_b\tsettled\twhy\n'); e=lambda s:re.sub(r'(?<=[\dw?(/])w|w(?=[\dw?0])',lambda m:'8',s.replace('barre:','struck:').replace('ajout:','+').replace('marge','margin'))
    for z,a,b,w in PLACES: f.write('\t'.join([z[:3]+('L' if z[3]=='G' else 'R')+z[4:],e(a),e(SRC['b'].get(z,'(other line)')),e(b) or '(nothing)',w])+'\n')
