# batir2.py : transcription reglee, decodage et cle etendue (vues a 2000 px), apres les mesures 4 et 5
import sys, re, collections; sys.path.insert(0, 'outils')
from lire156 import *
I = 'image'; BB = 'image; copy B'
R = [('008D.3','[1012 ww3? 277]=le President du Conseil?','[1012 883 277]=le_President_du_Conseil','one gloss over three numbers'),
('008D.11','29?=i','20=i','copy B 20; no number of the key ends in 9'),('008D.11','177=na','177=pa',BB),('008D.12','177=na','177=pa',BB),
('008D.15','35=ti?','35=i',BB),('008D.18','2w3=eu?','283=en',BB),
('009G.4','1w6=pu?','186=qui',I),('072G.1','5w3=geld?','583=gel(d?)','image: g, e or o, l, and a last letter like l; a German word (Geld)'),('026G.5','202=ar?','202=re','image; "presceance", 202 written for 201'),
('026G.16','16=t','16=f','image; "fluxion"'),('026G.17','(6/w)0=x?','80=x','image: 80 written over'),('026G.17','18(1/7)=po','181=po','image: written over'),
('026G.18','60 305','[barre:60] 305','image: 60 without a gloss, blotted'),
('026D.3','204=ru','205=ru','image has 204; slip for 205'),('026D.9','21=k?','21=i','image: 21 with i; slip for 20'),
('026D.14','10w2=Chufen:?','1082=Sinzend:',BB),('026D.15','672=?','672=Elect:','image: "de Elect:"'),('026D.18','2w3=?','283=en',BB),
('026D.22','330?=ni?','330=u?','image: gloss blotted; the word is "voudrois": the glosses n and im above 52 and 203 are slips of the decipherer'),
('043D.3','15(0/9)=ho','150=ho',BB),('043D.5','30=er?','30=e',BB),('043D.8','160=les','160=le',BB),('043D.10','257=qs?','257=af','image; copy B af'),
('043D.10','33w=ur','338=us',BB),('043D.10','w6?=r?','56=r',BB),
('049D.2','w1=v?','81=y',BB),('049D.5','20=a?','20=a','image: a over 20, i.e. "a" for "à"'),('049D.6','420?=P.E.','428=P.E.',BB),('049D.7','16=g?','16=f',BB),
('072D.3','2(9/0)=j','20=j',I),('072D.8','30w=ll','38=ll','image: 38'),('072D.10','1w6=qu ','186=qui ','image: qui'),('072D.13','2(0/6)0=ra','200=ra',I),
('079D.6','223=te?','223=to','image: "to" over a cancelled syllable; 223 for 222'),('079D.7','57(w/0)?=s','57=s',BB),('079D.8','132=g?','132=gi',BB),
('085D.17','42(5/1)=Elect.','425=Elect.',I),('085D.17','1128?=?','1128=viel','image: "viel", in German'),('085D.17','1(0/6)7=mi','167=mi',I),('085D.18','1(7/5)2=ne','172=ne',I),
('091G.13','22=l?','22=l',BB),('091G.18','113=ci?','113=ci','image; "ici, comme c\'etoit"'),
('091G.20','(2/3)03?=im','203=im','image: 203; the word is "conviendroit", the gloss im is a slip of the decipherer'),('091G.20','50=n?','50=m',I),('091G.20','53=m?','53=p','image; "longtemps"'),
('091D.2','626=Sr? maisons','626=S.maisons','image: "S:r maisons", over one number'),('091D.3','10w3?=?','1083=Starenb','image: "Comte Starenb"; the two copies fail or read "fuorenti?"'),
('091D.6','766=?','766=Lorraine','image; copy B Lorraine?'),
('097G.3','6(7/w1)2','672',I),('109G.11','w76=Prince?','876=Prince',BB),
('109G.5','121=da','121=do','image; "demandons"'),
('109D.5','624=Duc','625=Duc','image has 624; slip for 625'),
('127G.2','75=te?','75=t','image: gloss corrected'),
('139D.4','13=G? 1152=eneral?','13=d 1152=Unertl','image: "d Unertl"'),('139D.5','w57=Obristhofmer?','857=Obrist..mer','image: "Obrist" and "mer", the middle not settled (Hofmeister or Kämmerer)'),
('150D.3','521=P.euge:?','521=P.Eugen','image: "P. Euge:"'),('150D.6','115w=V.S?','1158=V.E','image: V. and a letter; elsewhere V.E.'),('150D.7','228?=vo','228=vo',I),('150D.11','45(0/6)=Coleg:?','456=Cologne',I),
('157D.6','w(w/9)w=Prusse?','888=Prusse',I),('157D.8','w30=negotiation?','830=negotiation','image: written over'),
('223G.1','225=va?','225=va',I),('223G.6','75=te?','75=t',I),('223G.16','810=Munic?','810=Munic',I),('223G.13','257=af?','257=af',I)]
A = []; B = {}
for g in ('g1','g2','g3'):
    for l in open(f'copies/{g}-a.txt', encoding='utf-8'):
        m = re.match(r'^W156_(\d{3}[GD])\.(\w+): ?(.*)$', l.rstrip('\n'))
        if m: A.append([m[1], m[2], m[3]])
    B.update(lire(f'copies/{g}-b.txt'))
src = {(a, b): c.replace('St Saphor', 'St.Saphor').replace(' + ', ' A. ').replace('goll? A.', 'geld? A.') for a, b, c in A}; out = ['line\tcopy_a\tsettled\twhy']
LR = lambda p: p.replace('G', 'L').replace('D', 'R')
w8 = lambda s: re.sub(r'(?<![A-Za-z])[0-9w(/)?]*w[0-9w(/)?]*(?=[=\s]|$)', lambda m: m[0].replace('w', '8'), s)
for k, a, b, y in R:
    if not y or y == 'x': 
        if a != b and y == '' and a in src[tuple(k.split('.'))]: src[tuple(k.split('.'))] = src[tuple(k.split('.'))].replace(a + ' ', '', 1)
        continue
    p = tuple(k.split('.')); assert a in src[p], (k, a, src[p]); src[p] = src[p].replace(a, b, 1); out.append(f'{LR(p[0])}.{p[1]}\t{w8(a)}\t{b}\t{y}')
# un "?" de la copie A tombe si la copie B a le meme nombre et la meme glose, ou une glose lue de meme sans "?"
pages = list(dict.fromkeys(a for a, _, _ in A)); reste = []
UNG = ('007D', '008G', '199D')
for p in pages:
    if p in UNG: continue
    y = [t for t in B['W156_' + p]]
    seq = []
    for (q, n), s in src.items():
        if q != p: continue
        for t in s.split():
            m = re.match(r'^([0-9w?()/]+)(?:=(\S+))?$', t)
            if m and re.search(r'\d', m[1]): seq.append((lectures(m[1]), m[2] or '', (q, n), t))
    x = [(a, b) for a, b, _, _ in seq]; y = [t for t in y if t != '#']; i = 0
    for a, b in aligner(x, y):
        if a is None: continue
        z = seq[i]; i += 1
        if '?' in z[3] or '(' in z[3]:
            nn = commun(a, b) if b else None; same = nn and norm(b[1]) == norm(z[1])
            if same: new = nn + ('=' + z[1].replace('?', '') if z[1] else ''); src[z[2]] = src[z[2]].replace(z[3], new, 1); out.append(f'{LR(z[2][0])}.{z[2][1]}\t{w8(z[3])}\t{new}\tcopy B the same')
            else: reste.append((z[2], z[3], b))
print('restent douteux :', reste)
open('settled-places-2.tsv', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
src = {k: w8(v).replace('  ', ' ').strip() for k, v in src.items()}
# cle
K = {}
for l in open('corpus/key-94d97920.tsv', encoding='utf-8').read().splitlines()[1:]:
    n, v, g, h, b = l.split('\t'); K[n] = [v, g, int(h), b]
n0 = set(K); pl = collections.Counter(); jus = collections.Counter()
t = open('PROTOCOLE-2.md', encoding='utf-8').read(); t = t[t.index('425 elector electeur'):t.index('\nLes 200')]; F = {z.split()[0]: z.split()[1:] for z in t.strip().rstrip('.').split(';')}
for g in ('g1','g2','g3'):
    x, y = lire(f'copies/{g}-a.txt'), lire(f'copies/{g}-b.txt')
    for p in x:
        for a, b in aligner(x[p], y.get(p, [])):
            n = commun(a, b)
            if n and norm(a[1]) and norm(a[1]) == norm(b[1]): jus[n, norm(a[1])] += 1
V2 = '2000-pixel images: '
NEW = {'267':('at','B','2 places, "et-at"'),'87':('w','B','1 place, "Mons. de W-il-he-l-m"; between 86 u and 88 x'),'183':('qua','B','2 places'),'230':('vu','B','1 place'),'256':('ad','B','1 place, "ad-roitement"'),
'257':('af','A','4 places (af-fa-i-re)'),'258':('ag','B','2 places, "ag-reable"'),'272':('ef','B','1 place, "ef-fet"'),
'283':('en','A','9 places (bi-en, ti-en-t, con-v-i-en-t); its place after 282 et suggests that the code meant eu'),'313':('oc','B','2 places, "oc-casion"'),
'330':('ud','D','no clear gloss; "mais je v-o-[330]-ro-is sçavoir"; between 328 uc and 333 ul'),'367':('Augspurg','B','1 place, "Augsbourg"'),
'583':('Geld','B','1 place, a German word above it, last letters not clear ("si tenace d[e] ..."); it stands between 578 guet and 587 General'),
'883':('president','C','one gloss, "le President du Conseil", over 1012 883 277'),'1012':('Reichshofrat','C','the same gloss; which word stands for which number is our split; between 1011 Römreich and 1015 Reichsvicecanzler'),
'1083':('Starhemberg','B','1 place, "le Comte Starenb.", read on the enlarged image; the two blind copies did not read it; next to 1082 Sinzendorff'),
'1102':('Theodor','B','1 place, "Duc Theodor"'),'1158':('V. E.','A','6 places, Votre Excellence'),'1186':('nouvelle','B','1 place, "cette nouvelle"; W is followed by Z in the code (Zeitung)'),
'26':('b','B','1 place here, 1 on image 139'),'72':('s','B','1 place, "am-ba-s-a-de"'),'362':('audienz','B','1 place (audience)'),'423':('Churfürst','B','1 place (S.A.E.)'),
'485':('durchleichtig','B','1 place, "Serenissime", now clear'),'556':('Ferdinand','B','1 place, "Duc Ferdinand", now clear'),'785':('ministerium','B','1 place, "ministeri" de l\'Empereur, now clear'),
'857':('grand chambellan','C','two glosses: "Gra: Chamb." (Dec 1726) and "Obrist..mer" (June 1726), both of Plettenberg; Kämmerer or Hofmeister (856) not settled'),
'400':('bayern','A',None),'21':None}
for n, z in NEW.items():
    if z and z[2]:
        if n == '26': z = ('b', 'B', '1 place, "s\'eta-b-li-r"')
        K[n] = [z[0], z[1], K.get(n, [0, 0, 0])[2], V2 + 'written above the number, ' + z[2] if n not in ('330',) else V2 + z[2]]
up = []
for n in K:
    if n in NEW: continue
    fs = {norm(x) for x in K[n][0].split('/')} | {norm(x) for x in F.get(n, [])}
    c = sum(k for (m, g), k in jus.items() if m == n and g in fs)
    if c >= 3 and K[n][1].split()[-1] in 'BCD': up.append(n); K[n][1] = 'A'; K[n][3] += f'; {c} glossed places on the 2000-pixel images'
print('passent en A :', up)
# sorties
T = ['# BayHStA, Gesandtschaft Wien 156. The other glossed pages seen at 2000 pixels, with the syllables and words written above the numbers (n=xx).',
'# Settled from two blind copies (verification/settled-places-2.tsv); the lying knot is written 8. L, R: left and right page of the image.',
'# Text without numbers is clear in the original. A gloss kept though the key shows a slip of the time is explained in settled-places-2.tsv. ... = line cut or not copied; ? = not settled. A. (or a cross) = a sign between clauses, never glossed.']
D = ['# The same pages: unedited output of key.tsv. "clear text", {value} grade C or D, <number> without value; syllables are parted by spaces.']
HD = {'008D':'before 18 December 1725, first page','009G':'Munich, 18 December 1725, end of the letter of 008','026G':'follows 025 right: letter of Munich, 4 January 1726','026D':'same letter','027G':'end of the same letter; Munich, 4 January 1726',
'043D':'early 1726, the Elector ill','049D':'early 1726, the Elector ill','072G':'end of a letter','072D':'first page of the letter of 073, 5 March 1726','079D':'Munich, 15 March 1726','085D':'another hand; between 15 and 29 March 1726 by its place in the volume','091G':'before 29 March 1726','091D':'Munich, 29 March 1726',
'097G':'before 12 April 1726','097D':'Munich, 12 April 1726','109G':'spring 1726 by its place in the volume','109D':'same letter','127G':'Munich, 9 May 1726','139G':'before 4 June 1726','139D':'Munich, 4 June 1726','150D':'first page of the letter of 151, 9 July 1726','157D':'summer 1726 by its place in the volume','187G':'Munich, September 1726','223G':'another hand, Winhöring, 22 October 1726'}
tot = 0; S1 = set(); cl0 = lambda v: v.replace(' ', '_')
for p in sorted([q for q in pages if q not in UNG], key=lambda z: (z[:3], z[3] == 'D')):
    h = f'# image {p[:3]} {"left" if p[3]=="G" else "right"}' + (', ' + HD[p] if HD[p] else ''); T += ['', h]; D += ['', h]
    for (q, n), s in src.items():
        if q != p: continue
        s = s.replace('[coupe]', '...'); T.append(f'{LR(p)}.{n}: {s}'); o = []; cl = []
        s2 = re.sub(r'\[1012 883 277\]=\S+', '1012 883 277', s); s2 = re.sub(r'\[barre:[^\]]*\]', '', s2)
        def vide():
            if cl: o.append('"' + ' '.join(cl) + '"'); cl.clear()
        dates = {('008D','2'),('049D','2'),('072D','2'),('079D','2'),('085D','2')}
        for tk in s2.split():
            m = re.match(r'^(\d+)(?:=(\S+))?$', tk)
            if m and not ((p, n) in dates and not m[2]):
                vide(); k = m[1]; tot += 1; S1.add(k); pl[k] += 1
                o.append(f'<{k}>' if k not in K else '{' + cl0(K[k][0]) + '}' if K[k][1].split()[-1] in 'CD' else cl0(K[k][0]))
            else: cl.append(tk)
        vide(); D.append(f'{LR(p)}.{n}: ' + ' '.join(o))
open('transcription-2.txt', 'w', encoding='utf-8').write('\n'.join(T) + '\n'); open('decryption-2.txt', 'w', encoding='utf-8').write('\n'.join(D) + '\n')
with open('key-2.tsv', 'w', encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tplaces_here\tbasis\n')
    for n in sorted(K, key=int): f.write(f'{n}\t{K[n][0]}\t{K[n][1]}\t{K[n][2] + pl[n]}\t{K[n][3]}\n')
print('nombres', tot, 'distincts', len(S1), '; cle', len(K), 'neufs', sorted(set(K) - n0, key=int), 'classes', collections.Counter(v[1].split()[-1] for v in K.values()))
print('sans valeur', [n for n in S1 if n not in K]); print([l for l in T if '?' in l and l[0] != '#'])
print({n: {g: c for (m, g), c in jus.items() if m == n} for n in ('26','72','256','257','258','283','313','400','1158','1082','413','810','87','183')})
