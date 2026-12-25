"""collate_papers.py: collate reading A with B1/B2 under RULE_PAPERS.md point 4. Adapted from collate_clear.py.
Changes: a line-end cut may be written - _ or =; runs of # that follow each other count as one token; '&' = 'et'; line 0 and page
numbers left out (listed apart). Writes collate/PLACES.tsv, collate/MERGED_<page>.tsv, collate/AGREE.tsv. Claude Opus 5.6, 21 Dec 2026."""
import re, unicodedata, difflib
from pathlib import Path
R=Path(__file__).resolve().parent.parent; O=R/'collate'; O.mkdir(exist_ok=True)
def norm(w):
    if w in('&','&.'): return 'et'
    w=''.join(c for c in unicodedata.normalize('NFD',w.lower()) if unicodedata.category(c)!='Mn').replace('ſ','s')
    return re.sub(r"[^\w#\[\]?:]",'',w).replace('_','').rstrip(':').lstrip(':').replace('v','u').replace('j','i')
def toks(p):
    out=[]
    for l in open(p,encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        if len(f)<3 or not f[1].strip().isdigit() or f[1].strip()=='0': continue
        t=re.sub(r'\[del: ([^\]]*)\]',lambda m:'[del:'+m[1].replace(' ','~')+']',f[2]); t=re.sub(r'(#[.,;:]?)(?=\S)',r'\1 ',t)
        for w in t.split(): out.append([int(f[1]),w])
    j=[]
    for ln,w in out:
        if j and j[-1][0]!=ln and re.search(r'\w[-_=]$',j[-1][1]) and not w.startswith('#'): j[-1][1]=j[-1][1][:-1]+w; j[-1].append(ln); continue
        if j and w[0]=='#' and j[-1][1][0]=='#': continue
        j.append([ln,w])
    return [(x[0],x[1],norm(x[1])) for x in j if norm(x[1])]
P=[];n=0;ag=[]
for fa in sorted((R/'A').glob('0*.tsv')):
    pg=fa.stem; h='B1' if (R/'B1'/fa.name).exists() else 'B2'; ta,tb=toks(fa),toks(R/h/fa.name)
    M=[];eq=0
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(a=[x[2] for x in ta],b=[x[2] for x in tb],autojunk=False).get_opcodes():
        if op=='equal': M+=[(ta[i][0],ta[i][1]) for i in range(i1,i2)]; eq+=i2-i1; continue
        n+=1; pid=f'P{n:03d}'
        P.append((pid,pg,h,str(ta[min(i1,len(ta)-1)][0]),' '.join(x[1] for x in ta[max(0,i1-4):i1]),' '.join(x[1] for x in ta[i1:i2]),' '.join(x[1] for x in tb[j1:j2]),' '.join(x[1] for x in ta[i2:i2+4])))
        M.append((ta[min(i1,len(ta)-1)][0],f'@{pid}@'))
    (O/f'MERGED_{pg}.tsv').write_text('line\ttoken\n'+''.join(f'{a}\t{b}\n' for a,b in M)); ag.append((pg,h,len(ta),len(tb),eq))
(O/'PLACES.tsv').write_text('id\tpage\treader\tline\tbefore\tA\tB\tafter\n'+''.join('\t'.join(p)+'\n' for p in P))
(O/'AGREE.tsv').write_text('page\treader\twords_A\twords_B\tequal\n'+''.join('\t'.join(map(str,a))+'\n' for a in ag))
for h in('B1','B2'):
    a=[x for x in ag if x[1]==h]; print(h,len(a),'pages',sum(x[2] for x in a),'tokens A',sum(x[4] for x in a),'equal')
print(len(P),'places')
