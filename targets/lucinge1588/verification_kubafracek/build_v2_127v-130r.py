"""Builds transcription_<page>_v2.txt for the pages of the 22 June 1588 letter after f. 127r: Brice Dudout's transcription
(rest/transcription/) aligned with blind_transcription_<page>.txt as in compare_letters.py, then changed only where decided:
- the eight name classes of build_v2_126r-127r.py (first|blind Q1|F1, U|B3, A2|A1, N|C1, C1|C2, E1|D2, K|A2) take the blind
  name, except S1|0: a blind sample (NOTES.md) went against the blind copy in 2 of 5 places of this class, so it is marked '?';
- every other difference follows settled_<page>.tsv (decision blind: the blind sign is taken, also when the first copy lacks it
  or has one sign too many; first: kept; open: kept with '?');
- names only: '2 *s-shape' is written n25, *capital-X as *bold-X; a '.' of the first copy is kept.
A difference that is in neither list is kept with '?'.
usage: python build_v2_127v-130r.py 127v [page ...]   (writes next to this script)"""
import os,re,sys
from compare import align
H=os.path.dirname(os.path.abspath(__file__))
C={('Q1','F1'),('U','B3'),('A2','A1'),('N','C1'),('C1','C2'),('E1','D2'),('K','A2')}
def rows(p):
    o=[]
    for l in open(p,encoding='utf-8'):
        m=re.match(r'(L\d+|M\d*):\s?(.*)',l.rstrip('\n'))
        if m: o.append((m.group(1),re.findall(r'<[^>]*>|\S+',m.group(2))))
    return o
cl=lambda x:x if x.startswith('*') else x.rstrip('?') or '?'
for p in sys.argv[1:]:
    S={}
    for l in open(H+f'/settled_{p}.tsv',encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        if len(f)==6 and f[0].isdigit(): S[(int(f[0]),int(f[2]),f[3],f[4])]=f[5]
    A=rows(H+f'/../rest/transcription/{p}.txt');B=[t for n,t in rows(H+f'/blind_transcription_{p}.txt') if n[0]=='L']
    Bc=[[x for x in t if not x.startswith('<')] for t in B if any(not x.startswith('<') for x in t)]
    out=[];k=0;cnt={'class':0,'blind':0,'first':0,'open':0,'S1|0':0,'other':0}
    for n,t in A:
        if n[0]!='L' or not any(not x.startswith('<') for x in t): out.append(n+': '+' '.join(t));continue
        k+=1;b=Bc[k-1] if k<=len(Bc) else []
        a=' '.join(t).replace('2 *s-shape','n25').split();toks=[x for x in a if not x.startswith('<')]
        cla=[cl(x) for x in toks];clb=[cl(x) for x in b];d,ops=align(cla,clb)
        # blind positions as compare_letters.py counts them (before merging 25)
        new=[];ia=0
        for i,x,j,y in ops:
            if x==y: new.append(toks[i-1]);continue
            dec=S.get((k,j,x if x!='n25' else '2',y))
            if x.startswith('*capital') and y.startswith('*bold'): new.append(y);continue
            if (x=='n25' or x=='.') and dec is None: new.append(toks[i-1]);continue
            if (x,y) in C: new.append(y);cnt['class']+=1;continue
            if (x,y)==('S1','0'): new.append(x+'?');cnt['S1|0']+=1;continue
            if dec=='blind':
                cnt['blind']+=1
                if y!='-': new.append(y)
                continue
            if x=='-': 
                if dec is None: cnt['other']+=1
                continue
            if dec=='first': new.append(toks[i-1]);cnt['first']+=1;continue
            new.append(x+'?' if not x.endswith('?') else x);cnt['open' if dec else 'other']+=1
        new=[x for x in new if x]
        assert not any(x.startswith('<') for x in a), 'clear text inside a cipher line: not handled'
        out.append(n+': '+' '.join(new))
    hdr=(f"# BnF Italien 2242, f. {p}. Brice Dudout's transcription (rest/transcription/{p}.txt) changed by build_v2_127v-130r.py: "
         f"{cnt['class']} signs renamed in seven name classes, {cnt['blind']} differences settled for the blind copy and {cnt['first']} for the "
         f"first (settled_{p}.tsv); {cnt['open']+cnt['S1|0']+cnt['other']} left open and marked '?' (first copy kept).")
    open(H+f'/transcription_{p}_v2.txt','w',encoding='utf-8',newline='\n').write(hdr+'\n'+'\n'.join(out)+'\n')
    print(p,cnt)
