"""places3.py: undecided places ({a|b}) in runs that hold a hole, M1-M4 and G1-G5, for a blind third look. Writes third/PLACES.tsv (with the
answer key, kept by the lead) and third/ASK.tsv (for the helper: page, line as written by a reader, the line's numbers with the place marked, the options
in an order fixed by a seed, no reading, no decode, no key)."""
import csv,re,sys,os,random
PK='/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/'
sys.path.insert(0,PK+'scripts'); import new_count as nc
TOK=r'\{[^}]*\}|~?x?[\d?]+'
holes=set()
for f,key in ((PK+'READING_new_words.md','new'),(PK+'READING_g_words.md','g')):
    for l in open(f):
        c=[x.strip() for x in l.split('|')]
        if len(c)>5 and c[-2]=='hole':
            holes.add((c[1],c[2]) if key=='new' else (c[1],c[2]))
P=[]
# M: walk the settled pages like new_count.letter_runs, keeping line and place
for L,pages in nc.LETTERS.items():
    R=[];prev=False;run=0
    for p in pages:
        for r in nc.page_rows(p):
            if (p,r['line']) in nc.CLEARNUM: prev=False; continue
            t=re.sub(r'<\d+>|\[gl\]|\^\(|\)\^',' ',r['text'])
            t=re.sub(r'(?<![x{|\d])(\d{4})(?=\D|$)',r'#\1',t)
            t=re.sub(r'(?<![x{|\d])(\d{1,4})(?=\s?[.,]\s?\)?(\s|$)(?!$))',lambda m:'#'+m.group(1) if (int(m.group(1))<32 or int(m.group(1))>=1000) else m.group(1),t)
            t=re.sub(r'(?<![x{|\d])(\d)(?=e\b)',r'#\1',t)
            line_nums=[];marks=[]
            for w in re.findall(r'#\d+\.?|'+nc.NUM+r'|[^\s\d{}#]+',t):
                if prev and w.startswith('#') and 10<=int(w[1:].rstrip('.'))<1000: w=w[1:].rstrip('.')
                if re.fullmatch(nc.NUM,w):
                    if not prev: run+=1
                    cw=nc.clean(w); line_nums.append(cw)
                    if cw.startswith('{') and (L,str(run)) in holes: marks.append((len(line_nums)-1,cw,run))
                    prev=True
                elif re.search(r'\w',w): prev=False
            for i,cw,rn in marks:
                shown=' '.join(('[[?]]' if k==i else ('{?}' if x.startswith('{') else x)) for k,x in enumerate(line_nums))
                P.append(dict(paper=L,page=p,line=r['line'],run=str(rn),value=cw,shown=shown,idx=f'line:{i}'))
# G: settled files have runs only; line from H's numbers file by alignment
sys.path.insert(0,'scripts'); from align import norm
import difflib
for paper,pages in {'G1':'0046R 0047L 0050R 0051L 0051R','G2':'0052R','G4':'0063R 0064L','G5':'0080R'}.items():
    for p in pages.split():
        R=list(csv.DictReader(open(f'settledG55/{p}.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
        a=[(r['run_no'],w,ti) for r in R for ti,w in enumerate(re.findall(TOK,r['numbers']))]
        h=[]
        for r in csv.DictReader(open(f'../H/{p}.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
            t=re.sub(r'<\d+>|\[gl\]|\^\(|\)\^|=','',r['text'])
            for w in re.findall(TOK,t): h.append((r['line'],w))
        s=difflib.SequenceMatcher(None,[norm(x[1]).__repr__() for x in a],[norm(x[1]).__repr__() for x in h],autojunk=False)
        amap={}
        for op,i1,i2,j1,j2 in s.get_opcodes():
            if op in ('equal','replace') and i2-i1==j2-j1:
                for k in range(i2-i1): amap[i1+k]=j1+k
        for k,(rn,w,ti) in enumerate(a):
            if w.startswith('{') and (p,rn) in holes and k in amap:
                ln=h[amap[k]][0]; same=[j for j,x in enumerate(h) if x[0]==ln]
                shown=' '.join(('[[?]]' if j==amap[k] else re.sub(r'\{.*\}','{?}',h[j][1]) if h[j][1].startswith('{') else h[j][1]) for j in same)
                P.append(dict(paper=paper,page=p,line=ln,run=rn,value=w,shown=shown,idx=f'run:{ti}'))
os.makedirs('third',exist_ok=True); rnd=random.Random(20261222)
OUT=sys.argv[1] if len(sys.argv)>1 else 'third'
with open(f'{OUT}/PLACES.tsv','w') as g, open(f'{OUT}/ASK.tsv','w') as q, open(f'{OUT}/IDX.tsv','w') as z:
    z.write('id\tidx\n')
    g.write('id\tpaper\tpage\tline\trun\tsettled\toptions_shown\n'); q.write('id\tpage\tline\tnumbers_of_the_line\toptions\n')
    for i,x in enumerate(P,1):
        o=x['value'].strip('{}').split('|'); rnd.shuffle(o)
        g.write(f"Q{i:03d}\t{x['paper']}\t{x['page']}\t{x['line']}\t{x['run']}\t{x['value']}\t{' / '.join(o)}\n")
        z.write(f"Q{i:03d}\t{x['idx']}\n")
        q.write(f"Q{i:03d}\t{x['page']}\t{x['line']}\t{x['shown']}\t{' / '.join(o)}\n")
from collections import Counter; print(len(P),Counter(x['paper'] for x in P))
