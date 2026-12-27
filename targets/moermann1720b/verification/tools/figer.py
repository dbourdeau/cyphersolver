# writes the settled transcription from copy A; every place that departs from copy A, or where the copies differ on a number, is in PLACES
import re,sys
PLACES=[ # line, copy A text, settled text, copy B, why
('W138_030D.18','besser?','lassen','lassen','clear word; sense'),
('W138_030D.24','[ajout:u.? discursion?]','[ajout:discursive?]','discursive?','clear word'),
('W138_032G.14','wurde','würde','würde','clear word'),
('W138_033G.6','1121?','1121','1121',''),
('W138_033G.18','[barre:(4/6)70] [ajout:305] 652','[barre:670] [ajout:305] 652','670','image: 470 inserted before 758, 305 inserted before 652'),
('W138_033G.22',' [ajout:3(0/w)]   (ajout en fin de ligne, après deux traits d\'appel)','','30 in line 23','image: the inserted 30 belongs after 758, next line'),
('W138_033G.23','75w   (deux traits d\'appel après 75w)','75w [ajout:30]','75w [ajout:30]','image'),
('W138_033D.1','zuerben? _gleich?','zu eben dgleich?','zu eben dgleich?','clear words; sense'),
('W138_033D.2','2(w/0)0','200','200 or 280','sense: de-c-la-ra-ti-on'),
('W138_033D.17','ande','andre','andre','clear word'),
('W138_033D.24','3(0/w)5','305','305','image'),
('W138_034G.18','hat [ajout:3w5] 2w0','hat [ajout:3w5] 2w0','2w0 [ajout:3w5?]','image: 385 stands above the line, with two strokes before 280'),
('W138_034D.5','111','111','111 or 171','sense: ca-t-ho-li-sche'),
('W138_034D.2','622','622','622 or 632','sense: Hoffnung, "the said"'),
('W138_034D.15','72(1/7)2','722','722, last figure doubtful','image'),
('W138_035G.10','47(0/6)?','476','(4/6)7_','image: overwritten and stained, 476'),
('W151_081D.14','10w(2/3).','10w3.','10w3?','sense: next sentence is about 1082; doubtful'),
('W151_086D.13','www?.','www.','ww(w/1)?','image'),
('W138_105G.2','2w0 272','2w0 272','2w0? 272 [ajout:sein?] 1?','image: 272 stands where 277 en is wanted'),
('W138_105G.3','20w 15','20w 15','2w0? 15','sense: si-e'),
('W138_105G.14','667','667','667','image'),
('W151_112G.1','22(0/8)','220','228 or 220','image'),
]
DATES={'W138_030G.1','W138_030G.3','W138_032G.m10','W138_035D.3','W138_035D.m3','W138_037G.20','W138_037G.21','W138_032D.3','W138_032D.m1','W138_034D.m2','W138_034D.m3','W138_035G.21','W138_035G.22','W151_078D.m5','W151_082G.12','W151_087G.13','W151_087G.15','W151_090D.8','W151_090D.11','W151_111D.m1'}
FR=[(r'\s*\([^()]*(ligne|bas de page|haut de page|croix double|voir m\d|surchargé)[^()]*(\([^()]*\))?[^()]*\)',''),(r'\[barre:','[struck:'),(r'\[ajout:','[+'),(r'\[marge\]','[margin]'),(r'\[feuillet\]','[sheet number]'),(r'\[somme\]','[sum]'),(r' ?\[date\]','')]
def fige(src,pages=None,saut=()):
    out=[];used=set();last=None
    for l in open(src,encoding='utf-8'):
        m=re.match(r'^(W1\d\d_\d{3}[GD])\.(m?\w+): ?(.*)$',l.rstrip('\n'))
        if not m or (pages and m[1] not in pages) or m[1] in saut: continue
        k=m[1]+'.'+m[2]; s=m[3]
        for i,(z,a,b,_,_) in enumerate(PLACES):
            if z==k and a in s: s=s.replace(a,b,1); used.add(i)
        for a,b in FR: s=re.sub(a,b,s)
        if k in DATES or '[sheet number]' in s: s=re.sub(r'\b(\d[\dw]*)',r'{\1}',s)
        s=re.sub(r'(?<![\w{])([\dw?]*\d[\dw?]*)(?=[\]\s.,;:=]|$)',lambda q:q[1].replace('w','8').replace('?',''),s)
        s=re.sub(r'\bww+\b',lambda q:q[0].replace('w','8'),s)
        if last and last!=m[1]: out.append('')
        last=m[1]; im='image '+m[1][5:8]+(' left' if m[1][8]=='G' else ' right')
        if not out or out[-1]=='': out.append('# '+im)
        out.append(f'{m[1][5:8]}{"L" if m[1][8]=="G" else "R"}.{m[2]}: '+s.strip())
    return out,used
H='# BayHStA, Gesandtschaft {}. {}\n# Settled from two blind copies; the lying knot is written 8. [+ ...] inserted, [struck: ...] cancelled, [margin] sign for the marginal text, {{n}} date, sum or sheet number, not cipher.\n# L, R: left and right page of the image; m: marginal line. n=xx: written above the number at the time.\n'
J=[('wien138-2mar1720','Wien 138','Draft, Vienna, 2 March 1720','copies/n1-a.txt',['W138_030G','W138_030D','W138_031G','W138_031D','W138_032G']),
('wien138-6mar1720','Wien 138','Draft, Vienna, 6 March 1720','copies/n2-a.txt',None),
('wien138-9mar1720','Wien 138','Draft, Vienna, 9 March 1720','copies/n1-a.txt',['W138_035D','W138_036G','W138_036D','W138_037G']),
('wien138-other','Wien 138','Pages with few or no syllables written above','copies/g2-a.txt',['W138_017D','W138_103D','W138_105G']),
('wien151-1725','Wien 151','Draft of 6 June 1725 (images 078-092): only the lines with numbers and their neighbours','copies/w151-a.txt',None),
('wien151-ps','Wien 151','Postscripts, images 111-112: only the lines with numbers','copies/g2-a.txt',['W151_111D','W151_112G'])]
if __name__=='__main__':
    import os; U=set(); os.makedirs('fige',exist_ok=True)
    for n,v,t,src,p in J:
        o,u=fige(src,p); U|=u; open(f'fige/{n}.txt','w',encoding='utf-8').write(H.format(v,t)+'\n'.join(o)+'\n')
    print('unused',[PLACES[i][0] for i in range(len(PLACES)) if i not in U])
    with open('settled-places.tsv','w',encoding='utf-8') as f:
        f.write('line\tcopy_a\tcopy_b\tsettled\twhy\n')
        cl=lambda s:re.sub(r'\s*\([^()]*(ligne|appel)[^()]*\)','',s).replace('barre:','struck:').replace('ajout:','+').strip()
        for z,a,b,c,w in PLACES: f.write('\t'.join([z[:9].replace('G','L').replace('D','R')+z[9:],cl(a),cl(c),cl(b) or '(moved)',w or 'agreed, doubt sign dropped'])+'\n')
