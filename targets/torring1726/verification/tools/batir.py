# batir156.py : transcription reglee, decodage, cle etendue (Wien 156)
import re, os, collections
R = [  # place, lecture de la copie C, lecture retenue, motif (image agrandie ; la cle etait connue)
('073G.1','2w=D w6=u','28=d 86=u','capital in the gloss; same letters'),
('073G.7','162=lo? 310=it A','162=[blotted] 310=it A','gloss blotted: first "ois", corrected; the A before 118 is a sign, not explained'),
('073G.14','670=S.M.g?','670=S.M.I','copy B: S.M.I'),
('073G.17','51(3/w)=? 625=? 305=in? 10=a 305=rin? 15=e 30=e?','513=Ertz 625=hertzog 305=in 10=a 305=in 15=e 30=e','image: "Ertz hertzog in" written over a cancelled word; aînée'),
('073G.18','111=ca?','111=ca','image'),
('073G.19','1030=StSapho?','1030=StSapho','image; both copies doubt, C "StSapho", B "St Saplio"'),
('073G.19','V15w? 15w=la','V [?158] 158=la','image: 158 written on the clear letters "V. E."; not settled'),
('073D.1','w(w/0)0=ambassad','880=ambassad','image: two knots and a zero'),
('073D.2','321=on? 61=t 220=te? 16w=mo 301=ig?','321=on 61=t 220=te 168=mo 301=ig','image; copy B the same'),
('073D.2','200?=ra','200=ra','copy B the same'),
('073D.3','75=t?','75=t','image: t or d'),
('073D.3','425=Elect? 11w=de 456=Collen?','425=Elect 118=de 456=Collen','image; copy B: Electr?, Colog?n'),
('073D.6','33(6/0)=un','336=un','image'),
('073D.9','2w1?=es','281=es','copy B the same'),
('151G.4','672=S.a.E?','672=S.a.E','copy B the same'),
('151G.9','6_=S','61=S','image: 61; the gloss is s (sans)'),
('151G.13','(9/7)25','425','image: 425, no gloss'),
('151G.13','qu\'on? fait','qu\'on fait','image'),
('151G.13','soupconne?','soupçonne','image'),
('253D.6','8?00=Mr','800=Mr','image: upright 8'),
('253D.10','w57=Gra:Chancel?','857=Gra:Chamb','image: "Gra: Chamb."; copy B "Gra:Chanc:"'),
('025D.3','30?=E','30=E','image'),
('025D.3','(4/7)70=ec?','270=ec','image: first figure written over; 270 is ec in the key'),
('025D.5','163=lu?','163=lu','copy B the same'),
('025D.6','70?=r?','70=r','image: written over'),
('025D.7','5?w5=V','85=V','image: a stroke before the knot; copy B 85'),
('025D.9','7(6/0)=V','76=V','image'),
('025D.10','12?=c','12=c','image'),
('025D.10','1152=unerte?','1152=Unertl','image; copy B Unertl?'),
('025D.15','202=ro?','202=ri','image: gloss written over'),
('025D.16','73?=S','73=S','copy B the same'),
('025D.17','1152=unerte?','1152=Unertl','copy B Unertl'),
('025D.19','201?=re','201=re','image: blot'),
('025D.20','71?=S','71=S','copy B the same'),
('025D.20','672=S.a.E?','672=S.a.E','copy B the same'),
('025D.21','42w=Pri:Elect?','428=Pri:Elect','image; copy B "Sti:Elect:"')]
src = {}
for l in open('copies/n-c.txt', encoding='utf-8'):
    m = re.match(r'^W156_(\d{3}[GD]\.\w+): (.*)$', l.rstrip('\n'))
    if m: src[m[1]] = m[2]
w8 = lambda s: re.sub(r'(?<![A-Za-z])[0-9w]*w[0-9w]*(?=[=\s]|$)', lambda m: m[0].replace('w', '8'), s)
out = ['line\tcopy_c\tsettled\twhy']
for p, a, b, y in R:
    assert a in src[p], (p, a, src[p]); src[p] = src[p].replace(a, b, 1); out.append(f'{p.replace("G", "L").replace("D.", "R.")}\t{w8(a)}\t{b}\t{y}')
src = {k: w8(v) for k, v in src.items()}
assert not [k for k, v in src.items() if re.search(r'\d\?|\?=|=\?', v)], [v for v in src.values() if re.search(r'\d\?|\?=|=\?', v)]
open('settled-places.tsv', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
NEW = {  # nombre : valeur, classe, motif
'307': ('ir', 'B', 'written above the number, 9 July 1726, 1 place'),
'170': ('mu', 'B', 'written above the number, 1 place; was C'),
'180': ('pi', 'B', 'written above the number, 5 Mar 1726, 1 place; was D'),
'561': ('frankreich', 'B', 'written above the number, 5 Mar 1726, 2 places (France); was C'),
'632': ('heurat', 'A', 'written above the number, 3 places (Mariage); was C'),
'261': ('am', 'A', 'written above the number, 5 places (am-i, am-ba-ss-a-d, am-be-l-la-n-d); was an; between 260 al and 262 an'),
'263': ('ap', 'B', 'written above the number, 9 July 1726, 1 place'),
'323': ('or', 'B', 'written above the number, 2 places'),
'350': ('ut', 'A', 'written above the number, 5 places'),
'437': ('com', 'A', 'written above the number, 4 places; opens "General-com-mi-s-ar-i-u-s" in moermann1720 (587 437 167 72 265 20 77 60)'),
'556': ('Ferdinand', 'C', 'written above the number, 1 place, both copies, figures blurred ("Mon-se-ig-ne-ur le Duc [556]"); also a cancelled 556 before "Herzogs Printzen" in moermann1725, 4 Apr 1725'),
'785': ('ministere', 'C', 'gloss and figures blurred, 1 place ("du [785] de l\'Empereur"), the two copies do not agree; fits "dem kaiserlich 772 [785] nichts zumelden" in moermann1725b and "das spannische [785]" in moermann1720'),
'830': ('negotiation', 'B', 'written above the number, 2 places, the second blurred'),
'857': ('grand chambellan', 'C', 'written above the number "Gra: Chamb.", 1 place, of Plettenberg; moermann1725 had obristlieutenant from an abbreviated gloss on which its copies differ'),
'1030': ('Saint-Saphorin', 'B', 'given in the letter itself: "Mons. de Saint Saphorin, que nous marquerons dorenavant [1030]"; then "St Sapho" above it, 5 Mar 1726'),
'188': ('qu', 'B', 'written above the number, 5 Mar 1726, 4 places; was D'),
'413': ('baron', 'B', 'written above the number, 1 place; was D'),
'456': ('Cölln', 'A', 'written above the number, 4 places (Cologne, Collen); was D'),
'485': ('durchleichtig', 'C', 'above the number "Serenissime", 1 place, blurred, copies differ; was D'),
'521': ('eugeni', 'B', 'written above the number, Dec 1726, 1 place (Eugene); was D'),
'523': ('Engelland', 'B', 'written above the number, 5 Mar 1726, 2 places (Angleterre); was D'),
'672': ('Ihro Churf. Drl.', 'A', 'written above the number, 4 places (S.A.E.); was D'),
'673': ('Ihro Drl.', 'B', 'written above the number, 1 place (S.A., before Prince Electoral); was D'),
'880': ('Pottschafter', 'B', 'written above the number, 5 Mar 1726, 1 place (Ambassad.); was D'),
'1152': ('Unertl', 'B', 'written above the number, 2 places here; was D')}
K = {}
for l in open('corpus/key-gelee.tsv', encoding='utf-8').read().splitlines()[1:]:
    n, v, g, _, b = l.split('\t'); K[n] = [v, g, 'moermann1725b']
neufs = [n for n in NEW if n not in K]
for n, t in NEW.items(): K[n] = list(t)
places = collections.Counter(); T = ['# BayHStA, Gesandtschaft Wien 156. Four pages of French letters from Munich to Mörmann, with the syllables and words written above the numbers (n=xx).',
 '# Settled from two blind copies (verification/settled-places.tsv); the lying knot is written 8. L, R: left and right page of the image; m: margin.', '# Text without numbers is clear in the original. The numbers 29 and 30 in dates are not cipher.']
D = ['# The same pages: unedited output of key.tsv. "clear text", {value} grade C or D, <number> without value; syllables are parted by spaces.']
LG = {'20': 0}
for pg, d in (('025D', 'image 025 right, no date on the page, before 26 February 1726'), ('073G', 'image 073 left, Munich, 5 March 1726'), ('073D', 'image 073 right'), ('151G', 'image 151 left, Munich, 9 July 1726'), ('253D', 'image 253 right, 26 December 1726 by a pencil note')):
    T += ['', '# ' + d]; D += ['', '# ' + d]
    for k in [k for k in src if k.startswith(pg + '.')]:
        kk = k.replace('G.', 'L.').replace('D.', 'R.'); T.append(f'{kk}: {src[k]}'); o = []; cl = []
        def vide():
            if cl: o.append('"' + ' '.join(cl) + '"'); cl.clear()
        for t in src[k].split():
            m = re.match(r'^(\d+)(?:=(\S+))?$', t)
            if m and not (kk == '025R.4' and t == '29'):
                vide(); n = m[1]; places[n] += 1
                o.append(f'<{n}>' if n not in K else '{' + K[n][0].replace(' ', '_') + '}' if K[n][1] in 'CD' else K[n][0].replace(' ', '_'))
            else: cl.append(t)
        vide(); D.append(f'{kk}: ' + ' '.join(o))
open('transcription.txt', 'w', encoding='utf-8').write('\n'.join(T) + '\n'); open('decryption.txt', 'w', encoding='utf-8').write('\n'.join(D) + '\n')
with open('key.tsv', 'w', encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tplaces_here\tbasis\n')
    for n in sorted(K, key=int): f.write(f'{n}\t{K[n][0]}\t{K[n][1]}\t{places[n]}\t{K[n][2]}\n')
print('cle', len(K), 'neufs', len(neufs), neufs, 'classe D', sum(v[1] == 'D' for v in K.values()), '; nombres', sum(places.values()), 'distincts', len(places), 'sans valeur', [n for n in places if n not in K])
