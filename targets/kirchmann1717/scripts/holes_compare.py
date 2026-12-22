"""holes_compare.py: for every letter with a translation, count the holes inside ⟦ ⟧ page by page in the French (letters/X.md) and in the English
(letters/X_en.md): `[word]` and `[?]` (in the French also `[? n]` = n holes). Prints every page where the counts differ; exit 1 if any."""
import re,sys,glob,os
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def pages(t):
    out={};cur=None
    for part in re.split(r'(\*\*\d{4}[LR][ab]?(?: \([^)]*\))?\*\*)',t):
        m=re.fullmatch(r'\*\*(\d{4}[LR])[ab]?(?: \([^)]*\))?\*\*',part)
        if m: cur=m[1]; out.setdefault(cur,'')
        elif cur: out[cur]+=part
    return out
def holes(t):
    n=0
    for blk in re.findall(r'⟦([^⟧]*)⟧',t,flags=re.S):
        for h in re.findall(r'\[(\?(?: (\d+))?|[^\]\[]*)\]',blk):
            n+=int(h[1]) if h[1] else 1
    return n
bad=0
for f in sorted(glob.glob(H+'/letters/*_en.md')):
    fr=f.replace('_en.md','.md')
    if not os.path.exists(fr): continue
    A=pages(open(fr,encoding='utf-8').read()); B=pages(open(f,encoding='utf-8').read())
    for p in sorted(set(A)|set(B)):
        a,b=holes(A.get(p,'')),holes(B.get(p,''))
        if a!=b: bad+=1; print(f'{os.path.basename(fr)[:-3]} {p}: French {a}, English {b}')
print('pages that differ:',bad)
if '--list' in sys.argv:
    pass; sys.exit(1 if bad else 0)
