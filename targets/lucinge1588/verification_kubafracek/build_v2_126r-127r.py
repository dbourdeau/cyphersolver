"""Builds transcription_<page>_v2.txt for ff. 126r, 126v, 127r: Brice Dudout's transcription (rest/transcription/) changed
only in eight classes of difference with the blind copy, where the image (sample crops of each class) supports the blind copy's
name: first|blind = Q1|F1 (round loop on a stem = n), U|B3 (angular cup = c), A2|A1 (bar with a foot = a), N|C1 (angular
three-sided sign = i), C1|C2 (round arch = m), E1|D2 (box with a stick on top = d), S1|0 (bold D = null), K|A2 (upright with
two bars = o). Applied on ff. 126v and 127r only; on f. 126r the two copies already use these names alike.
Every other difference is left as in the first copy and its sign gets a '?' (unsettled); a sign the blind copy has and the
first lacks is not added. Names only (25 written '2 *s-shape', capital/bold letters) are written as in the blind copy.
usage: python build_v2_126r-127r.py   (writes three files next to this script)"""
import os,re
from compare import align
H=os.path.dirname(os.path.abspath(__file__))
C={('Q1','F1'),('U','B3'),('A2','A1'),('N','C1'),('C1','C2'),('E1','D2'),('S1','0'),('K','A2')}
def rows(p):
    o=[]
    for l in open(p,encoding='utf-8'):
        m=re.match(r'(L\d+|M\d*):\s?(.*)',l.rstrip('\n'))
        if m: o.append((m.group(1),re.findall(r'<[^>]*>|\S+',m.group(2))))
    return o
def sig(t): return [x for x in t if not x.startswith('<') and x!='[x]' or False]
for p in ('126r','126v','127r'):
    A=rows(H+f'/../rest/transcription/{p}.txt');B=[r for r in rows(H+f'/blind_transcription_{p}.txt') if r[0][0]=='L']
    Bc=[t for n,t in B if any(not x.startswith('<') for x in t)]
    out=[];k=0;nch=nq=0
    for n,t in A:
        cip=[x for x in t if not x.startswith('<') and x!='[x]']
        if n[0]!='L' or not cip: out.append(n+': '+' '.join(t));continue
        b=[x for x in Bc[k] if not x.startswith('<')];k+=1
        # merge the two-token 25 of the first copy before aligning
        a=' '.join(t).replace('2 *s-shape','n25').split();a=[x for x in a]
        ia=[i for i,x in enumerate(a) if not x.startswith('<') and not x.startswith('(')==False or True]
        toks=[x for x in a if not x.startswith('<')]
        clean=[x if x.startswith('*') else x.rstrip('?') or '?' for x in toks];bb=[x if x.startswith('*') else x.rstrip('?') or '?' for x in b]
        d,ops=align(clean,bb);new=list(toks)
        for i,x,j,y in ops:
            if x==y or i==0 or x=='-': continue
            if y=='-' or (x,y) not in C or p=='126r':
                if x.startswith('*capital') and y.startswith('*bold'): new[i-1]=y;continue
                new[i-1]=x+'?' if not x.endswith('?') else x;nq+=1
            else: new[i-1]=y;nch+=1
        it=iter(new);res=[x if x.startswith('<') else next(it) for x in a]
        out.append(n+': '+' '.join(res))
    hdr=(f"# BnF Italien 2242, f. {p}. Brice Dudout's transcription (rest/transcription/{p}.txt) with {nch} signs renamed in eight "
         f"classes where the image supports the blind copy (build_v2_126r-127r.py); {nq} other differences marked '?', first copy kept.")
    open(H+f'/transcription_{p}_v2.txt','w',encoding='utf-8',newline='\n').write(hdr+'\n'+'\n'.join(out)+'\n')
    print(p,'renamed',nch,'unsettled',nq)
