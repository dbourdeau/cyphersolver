# transcription reglee, decodage, cle, comptes (Wien 154)
import re,os
from collections import Counter
K={}
for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],'moermann1725']
for l in open('ajouts.tsv',encoding='utf-8').read().splitlines()[1:]:
    n,v,g,b=l.split('\t'); K[n]=[v,g,b]
SRC={}
for f in 'anfg':
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^(W154_\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=m[2]
PLACES=[('W154_041G.8','1221','1121','image: 1221; 1121 von is taken from the sense (von hi-er ab-ge-he-n)'),
('W154_035D.17','(1/2)11','111','image: overwritten; Ca-pi-t-l'),
('W154_043G.19','10?11','1011','image: overwritten'),
('W154_043D.6','(5/9)1','51','image: open 5; re-de-n'),
('W154_043D.9','252','252','image: blot on the last figure, copy B has 520?; zu Wienn'),
('W154_045G.1','6_0?','608','image: written above the cancelled word; 600 possible'),
('W154_041D.m2','ww0','ww0','image: 880 as at line 2; copy B has 888'),
('W154_042D.m2','576','576','not in copy B at this place; image'),
('W154_044D.19','5w?','5w','image: open knot'),
('W154_059D.22','w7?6','w76','image: the 7 written over another figure'),
('W154_059D.m6','201?','201','image, against a cancelled word; conj-ec-tu-re-s'),
('W154_059D.m6','60?','60','the same'),
('W154_059D.29','(7/9)5','75','image; de-li-ca-t'),
('W154_059D.27','30 9 4','30 9 4','image: 9 and 4 stand apart, not explained'),
('W154_060G.20','11w?','11w','image: high first loop'),
('W154_152G.13','1?01','101','image: blot on the first figure; z-wi-sche-n'),
('W154_152G.14','51(7/3)','517','image: 513 possible; the Elector and Pfaltz'),
('W154_024G.21','(2/1)01','201','image: overwritten; re-nu-n-ti-er-et'),
('W154_024D.10','10?11','1011','image: blot on the 0'),
('W154_061D.5','b...ts?','billets?','clear word; image'),
('W154_151D.8','witiern?','[?witiern]','clear word, not settled'),
('W154_059D.m2','Malsknecht?','Malknecht','clear word; the addressee')]
used=set()
DOC=[('16jun1725','Postscript to the Elector, Vienna, 16 June 1725 (images 023-025)',['023D','024G','024D','025G','025D']),
('1aug1725','Postscript to the Elector, Vienna, 1 August 1725 (images 034 right-046 left)',['034D']+[f'0{i}{z}' for i in range(35,46) for z in 'GD']+['046G']),
('aug1725-malknecht','Postscript in French to Baron Malknecht, undated, after 28 August 1725 (images 059 right-062)',['059D','060G','060D','061G','061D','062G','062D']),
('3nov1725','Draft to the Elector, Vienna, 3 November 1725 (images 149 right-155 left)',['149D']+[f'{i}{z}' for i in range(150,155) for z in 'GD']+['155G']),
('7aug1725-toerring','Letter in French from Munich to Mörmann, 7 August 1725, part (images 049 right-050), with the syllables and words written above the numbers (n=xx)',['049D','050G','050D']),
('oct1725-rescript','Rescript from Munich to Mörmann, late October 1725 (images 129-131), with the syllables and words written above the numbers (n=xx); the bottom lines of 130 left and right are not copied',['129G','129D','130G','130D','131G','131D'])]
D8={'050D.16','050D.17','050G.m1','035D.m1','037D.m1','039D.m1','041D.m1','043D.m1','131D.15','131D.16','130D.7','049D.1x','036D.m1','038D.m1','040D.m1','042D.m1','044D.m1','045D.m1','151D.m1','153D.m1','040G.8','046G.11','149D.m6','149D.3','155G.22','154D.7','023D.m1','023D.m2','023D.m3','025D.11','059D.4'}
H='# BayHStA, Gesandtschaft Wien 154. {}\n{}\n# L, R: left and right page of the image; m: marginal line; a: address; f: sheet number.\n'
S1='# Settled from two blind copies; the lying knot is written 8. [+ ...] inserted, [struck: ...] cancelled, [margin] sign for the marginal text, {n} date or sheet number, not cipher.'
S2='# Unedited output of the key. "clear text", {value} grade D, <number> without value; syllables are parted by spaces.'
T=re.compile(r'\{[^}]*\}|\[struck:[^\]]*\]|\[\+|\]|(?<![\w])\d+(?:=[^\s\]]+)?|[^\s\]\[{]+|\[[^\]]*\]')
os.makedirs('fige',exist_ok=True);os.makedirs('decode',exist_ok=True); occ=Counter(); COM=[]
for name,t,pages in DOC:
    F=[];G=[];c=Counter();un=Counter();dis=[]
    for p in pages:
        ks=[k for k in SRC['a'] if k.startswith('W154_'+p+'.')]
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
                    n=m[1]; occ[n]+=name[-3:] not in('ing','ipt')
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
print(len(K),Counter(('new' if v[2]!='moermann1725' else 'old',v[1]) for v in K.values()))
with open('settled-places.tsv','w',encoding='utf-8') as f:
    f.write('line\tcopy_a\tcopy_b\tsettled\twhy\n'); e=lambda s:s.replace('barre:','struck:').replace('ajout:','+').replace('w','8') if re.search(r'\d',s) else s
    for z,a,b,w in PLACES: f.write('\t'.join([z[5:8]+('L' if z[8]=='G' else 'R')+z[9:],e(a),e(SRC['b'].get(z,'(other line)')),e(b),w])+'\n')
