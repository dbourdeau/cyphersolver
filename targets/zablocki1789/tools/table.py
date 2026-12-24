"""table.py: share of each reading (v10_relabel.measure_text), both readers, lower share = figure of record; joint share = words both readers
give unmarked and identical, over the larger token count (difflib on the token lists; the strictest view, reported beside it).
Erratum 24 Dec 2026: a line "Notes on the layout" at the end of two readings (reader H, Nos 59 and 63) was counted as text; it is now left out."""
import sys,os,re,glob,difflib,unicodedata
h=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[h+'/../../../docs',h]
import v10_relabel as v
def text(p): return re.sub(r'(?m)^Notes on the layout.*$','',open(p,encoding='utf-8').read())
MAP={}
for f in glob.glob('packs/MAP_*.tsv'):
    for l in open(f): 
        t=l.split('\t'); MAP[t[0]]=t[1]
def toks(p):
    b=v.reading_body(text(p)); b=re.sub(r'<!--.*?-->','',b,flags=re.S); b=re.sub(r'(?m)^[*`]*p\d+\.\w+[*`:]*',' ',b); b=re.sub(r'(?m)^#.*$','',b); b=re.sub(r'(\w)-\s*\n\s*-?(\w)',r'\1\2',b)
    o=[]
    for w in b.split():
        n=''.join(c for c in unicodedata.normalize('NFD',w.lower()) if unicodedata.category(c)!='Mn')
        if '[' in w or ']' in w: o.append('['+str(len(o))+w); continue
        n=re.sub(r"[^a-z0-9'_-]",'',n)
        if re.search(r'[a-z0-9]',n): o.append(n)
    return o
rows=[]
for L,no in sorted(MAP.items()):
    if not re.match(r'R\d\d',L): continue
    a,b=('E','F') if L[1]=='2' else ('G','H')
    pa,pb=[f'readings/raw_{x}/READING_{L}.md' for x in (a,b)]
    ma,mb=[v.measure_text(text(p)) for p in (pa,pb)]
    ta,tb=toks(pa),toks(pb); A=[x if x[0]!='[' else 'A'+x for x in ta]; B=[x if x[0]!='[' else 'B'+x for x in tb]
    j=sum(m.size for m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks())
    rows.append((no,L,ma,mb,min(ma['share'],mb['share']),j/max(len(A),len(B))))
print('despatch\tlabel\twords1\tholes1\tshare1\twords2\tholes2\tshare2\tof_record\tjoint')
for no,L,a,b,m,j in sorted(rows,key=lambda r:r[0]): print(no,L,a['words'],a['holes'],a['share'],b['words'],b['holes'],b['share'],'%.3f'%m,'%.3f'%j,sep='\t')
