"""collate_clear.py DIR1 DIR2 OUT pages...: collate two clear-text readings word by word (cipher numbers -> '#', glosses [gl] and small numbers dropped).
Words compared without accents, case and punctuation; equal stretches take reader 1's spelling. Writes OUT/<page>.tsv (reader 1's text with each
differing stretch as {r1|r2}) and OUT/PLACES.tsv."""
import csv,re,sys,os,difflib,unicodedata
KEEP='--keepnum' in sys.argv; A=[x for x in sys.argv[1:] if x!='--keepnum']
d1,d2,out=A[0:3]; pages=A[3:]
NUM=r'\{[^}]*\}|~?x?[\d?]+'
def words(path):
    W=[]
    for r in csv.DictReader(open(path),delimiter='\t',quoting=csv.QUOTE_NONE):
        t=re.sub(r'\^\([^)]*\)\^|\[gl\]|<\d+>','',r['text'])
        if not KEEP: t=re.sub(r'(?<![\w.])(?:'+NUM+r')(?:\s+(?:'+NUM+r'))*(?![\w])','#',t)
        t=re.sub(r'#(\s*#)+','#',t)
        for w in t.split(): W.append((r['line'],w))
    return W
def n(w):
    s=''.join(c for c in unicodedata.normalize('NFD',w.lower()) if unicodedata.category(c)!='Mn')
    s=re.sub(r"[^\w#]",'',s); return s.replace('v','u').replace('j','i').replace('y','i')
os.makedirs(out,exist_ok=True); P=[]
for p in pages:
    a=words(f'{d1}/{p}.tsv'); b=words(f'{d2}/{p}.tsv')
    An=[n(w) for _,w in a]; Bn=[n(w) for _,w in b]
    s=difflib.SequenceMatcher(None,An,Bn,autojunk=False); res={}
    for op,i1,i2,j1,j2 in s.get_opcodes():
        if op=='equal': continue
        x=' '.join(w for _,w in a[i1:i2]); y=' '.join(w for _,w in b[j1:j2])
        if not x.replace('#','').strip() and not y.replace('#','').strip(): continue
        ln=a[i1][0] if i1<len(a) else a[-1][0]
        P.append((p,ln,x,y)); res[i1 if i1<i2 else ('ins',i1)]=(i1,i2,y)
    with open(f'{out}/{p}.tsv','w') as g:
        g.write('page\tline\ttext\n'); cur=None; buf=[]; i=0
        lines={}
        k=0
        while k<len(a):
            if k in res:
                i1,i2,y=res[k]; x=' '.join(w for _,w in a[i1:i2])
                lines.setdefault(a[k][0],[]).append('{'+x+'|'+y+'}'); k=i2; continue
            if ('ins',k) in res:
                _,_,y=res[('ins',k)]; lines.setdefault(a[k][0],[]).append('{|'+y+'}')
            lines.setdefault(a[k][0],[]).append(a[k][1]); k+=1
        for l in sorted(lines,key=int): g.write(f'{p}\t{l}\t'+' '.join(lines[l])+'\n')
with open(f'{out}/PLACES.tsv','w') as g:
    g.write('page\tline\treader_1\treader_2\n'); [g.write('\t'.join(x)+'\n') for x in P]
print(len(P))
