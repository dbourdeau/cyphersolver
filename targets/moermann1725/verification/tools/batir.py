# transcription reglee, decodage, cle, comptes (Wien 153)
import re,os
from collections import Counter
K={}
for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],'moermann1720b']
for l in open('ajouts.tsv',encoding='utf-8').read().splitlines()[1:]:
    n,v,g,b=l.split('\t'); K[n]=[v,g,b]
SRC={}
for f in 'pfg':
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^(W153_\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=m[2]
PLACES=[('W153_280D.m3','Von Wuorte?','Von Unertl','image: the addressee, Baron Unertl'),
('W153_280D.7','[ajout:60] 715 [ajout:[barre:357]] [barre:55w] [barre:277] 1101','[ajout:60] 715 [barre:357] [barre:558] [barre:277] 1101','cancelled numbers, not used'),
('W153_281D.m1','76(6/0)','760','image: blot on the last figure; sense wants lutherisch, 766 is Lothringen'),
('W153_281G.3','gewis_en?','gelangen','image: written over the gutter; sense'),
('W153_249D.1','[barre:1w] [barre:201] [barre:51]','1w 201 51','image: struck, then restored by underlining; be-ge-h-re-n'),
('W153_282G.m1','herr?,','hier,','clear word; image'),
('W153_280D.m8','mir?','mir','clear word; image'),
('W153_106G.10','45(6/0)','456','overwritten; 456 at the second place'),
('W153_280D.m7','warumb?','was?','clear word; copy B; sense'),
('W153_256D.7','72(2/1)','722','overwritten; sense: Kaiserlich-e Minister'),
('W153_257D.20','20(7/1)?','207','image: blot on the 0'),
('W153_258D.18','(2/1)55','255','sense: ac-h-te'),
('W153_259G.20','202?','202','image: blot; ri fits'),
('W153_258D.m2','20w?','20w','sense: si-e'),
('W153_254D.13','610?','610','image'),
('W153_248G.m4','16(7/9)','167','sense: mi-t'),
('W153_248G.m4','4w1?','4w1','sense: dieselbe'),
('W153_248G.m5','11w?','11w','sense: re-de-n'),
('W153_249G.m3','112(0/1)','1120','sense: ver-g-ni-eg-en'),
('W153_252D.18','Künzendorf','Sinzendorf','clear word, as in the drafts named elsewhere'),
('W153_252G.12','[barre:20(1/2)?]','[barre:201]','cancelled, not used'),
('W153_252D.2','[barre:3(0/w)7?]','[barre:387]','cancelled, not used'),
('W153_249D.4','[barre:1(3/7)61?]','[struck:?]','cancelled, not used')]
used=set()
DOC=[('jan1725-fragment','Draft, part only (images 232-234), January 1725',['232G','232D','233G','233D','234G','234D']),
('27jan1725-part','Draft of 27 January 1725, part only (images 248-249)',['248G','248D','249G','249D']),
('2feb1725','Draft, Vienna, 2 February 1725 (images 251 right-253)',['251D','252G','252D','253G','253D']),
('17feb1725','Draft, Vienna, 17 February 1725 (images 254 right-261 left)',['254D','255G','255D','256G','256D','257G','257D','258G','258D','259G','259D','260G','260D','261G']),
('4apr1725','Postscript to Baron Unertl, Vienna, 4 April 1725 (images 280 right-284 left)',['280D','281G','281D','282G','282D','283G','283D','284G']),
('30dec1725','Letter from Munich to Mörmann, 30 December 1725 (images 105 right-108), with the syllables and words written above the numbers (n=xx)',['105D','106G','106D','107G','108D'])]
D8={'251D.m1','253D.20','254D.m5','261G.7','261G.8','280D.m10','284G.20','105D.m1','107G.m2','108D.15','282D.m1','233D.m1','249D.f','253D.f','256D.f','258D.f','260D.f','260D.m0'}
H='# BayHStA, Gesandtschaft Wien 153. {}\n{}\n# L, R: left and right page of the image; m: marginal line; a: address; f: sheet number.\n'
S1='# Settled from two blind copies; the lying knot is written 8. [+ ...] inserted, [struck: ...] cancelled, [margin] sign for the marginal text, {n} date or sheet number, not cipher.'
S2='# Unedited output of the key. "clear text", {value} grade D, <number> without value; syllables are parted by spaces.'
T=re.compile(r'\{[^}]*\}|\[struck:[^\]]*\]|\[\+|\]|(?<![\w])\d+(?:=[^\s\]]+)?|[^\s\]\[{]+|\[[^\]]*\]')
os.makedirs('fige',exist_ok=True);os.makedirs('decode',exist_ok=True); occ=Counter(); COM=[]
for name,t,pages in DOC:
    F=[];G=[];c=Counter();un=Counter();dis=[]
    for p in pages:
        ks=[k for k in SRC['a'] if k.startswith('W153_'+p+'.')]
        im='# image '+p[:3]+(' left' if p[3]=='G' else ' right'); F+=['',im];G+=['',im]
        for k in ks:
            s=SRC['a'][k]
            for i,(z,a,b,_) in enumerate(PLACES):
                if z==k and a in s: s=s.replace(a,b,1); used.add(i)
            s=re.sub(r'\s*\((?:crayon|num.ro|lignes|autre)[^)]*\)','',s); s=re.sub(r'\s*\[(?:autre main|signature|ligne)[^\]]*\]','',s)
            for _ in range(2): s=re.sub(r'\[ajout:\[barre:([^\]]*)\]\]',r'[barre:\1]',s)
            s=s.replace('[barre:','[struck:').replace('[ajout:','[+').replace('[marge]','[margin]').replace('„','=')
            q=k[5:]
            if q in D8: s=re.sub(r'(\d[\dw:]*)',r'{\1}',s)
            s=re.sub(r'(?<![\w{])([\dw?]*\d[\dw?]*)(?=[\]\s.,;:=]|$)',lambda m:m[1].replace('w','8').replace('?',''),s); s=re.sub(r'(?<!\w)www?(?!\w)',lambda m:m[0].replace('w','8'),s)
            lab=q[:3]+('L' if q[3]=='G' else 'R')+q[4:]; F.append(lab+': '+s.strip())
            o=[];cur=[]
            for x in T.findall(s):
                m=re.match(r'^(\d+)(=.*)?$',x.strip('.,;:?'))
                if m and not x.startswith('{'):
                    n=m[1]; occ[n]+=name!='30dec1725'
                    if cur: o.append('"'+' '.join(cur)+'"'); cur=[]
                    if n not in K: o.append(f'<{n}>'); c['open']+=1; un[n]+=1
                    elif K[n][1]=='D': o.append('{'+K[n][0]+'}'); c['D']+=1
                    else: o.append(K[n][0].replace(' ','_')); c['sure']+=1
                elif x.startswith('[struck'): pass
                elif x not in('[+',']'): cur.append(x.replace('[+','').strip('{}'))
            if cur: o.append('"'+' '.join(cur)+'"')
            G.append(lab+': '+' '.join(o))
    open(f'fige/{name}.txt','w',encoding='utf-8').write(H.format(t,S1)+'\n'.join(F)+'\n'); open(f'decode/{name}.txt','w',encoding='utf-8').write(H.format(t,S2)+'\n'.join(G)+'\n')
    n=sum(c.values()); COM.append(f'{name}: {n} numbers, {c["sure"]} published or glossed value, {c["D"]} grade D, {c["open"]} open {dict(un)}')
print('\n'.join(COM)); print('unused',[PLACES[i][0] for i in range(len(PLACES)) if i not in used])
with open('key.tsv','w',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tplaces_here\tbasis\n')
    for n in sorted(K,key=int): f.write('\t'.join([n,K[n][0],K[n][1],str(occ[n]),K[n][2]])+'\n')
print(len(K),Counter(('new' if v[2]!='moermann1720b' else 'old',v[1]) for v in K.values()))
with open('settled-places.tsv','w',encoding='utf-8') as f:
    f.write('line\tcopy_a\tcopy_b\tsettled\twhy\n'); e=lambda s:s.replace('barre:','struck:').replace('ajout:','+').replace('w','8') if re.search(r'\d',s) else s
    for z,a,b,w in PLACES: f.write('\t'.join([z[5:8]+('L' if z[8]=='G' else 'R')+z[9:],e(a),e(SRC['b'].get(z,'(other line)')),e(b),w])+'\n')
