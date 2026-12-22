"""make_k4.py: the list for a fourth blind reader K4: the 166 places of third/PLACES.tsv plus 20 control places, mixed in a seeded order with new ids.
Controls: numbers from 200 to 225 on the G pages that readers A, B (package, 9-18 Dec 2026) and H (21 Dec 2026), each blind, all gave identically,
10 struck and 10 plain, drawn by seed; shown like the others (struck/plain as the two options). Writes fourth/ASK.tsv (for K4) and fourth/KEY.tsv (kept here)."""
import csv,re,random,difflib,sys
sys.path.insert(0,'scripts'); from align import norm
PK='/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/transcriptions/'
TOK=r'\{[^}]*\}|~?x?[\d?]+'
C=[]
for p in '0046R 0047L 0050R 0051L 0051R 0052R 0063R 0064L 0080R'.split():
    A=list(csv.DictReader(open(PK+p+'_A.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)); B={r['run_no']:r for r in csv.DictReader(open(PK+p+'_B.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
    a=[]
    for r in A:
        ta=re.findall(TOK,r['numbers']); tb=re.findall(TOK,B[r['run_no']]['numbers']) if r['run_no'] in B else []
        for i,w in enumerate(ta): a.append((w, tb[i] if len(tb)==len(ta) else None))
    h=[]
    for r in csv.DictReader(open(f'../H/{p}.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
        t=re.sub(r'<\d+>|\[gl\]|\^\(|\)\^|=','',r['text'])
        for w in re.findall(TOK,t): h.append((r['line'],w))
    s=difflib.SequenceMatcher(None,[repr(norm(x[0])) for x in a],[repr(norm(x[1])) for x in h],autojunk=False)
    for op,i1,i2,j1,j2 in s.get_opcodes():
        if op!='equal': continue
        for k in range(i2-i1):
            wa,wb=a[i1+k]; ln,wh=h[j1+k]
            m=re.fullmatch(r'(x?)(2[0-2]\d)',wa or '')
            if m and wa==wb==wh and 200<=int(m[2])<=225:
                same=[x for x in h if x[0]==ln]; pos=[j for j,x in enumerate(h) if x[0]==ln].index(j1+k)
                shown=' '.join('[[?]]' if q==pos else ('{?}' if x[1].startswith('{') else x[1]) for q,x in enumerate(same))
                C.append(dict(page=p,line=ln,value=wa,struck=bool(m[1]),num=m[2],shown=shown))
rnd=random.Random(7720261222)
cs=[c for c in C if c['struck']]; cp=[c for c in C if not c['struck']]
print('candidates struck',len(cs),'plain',len(cp))
ctrl=rnd.sample(cs,10)+rnd.sample(cp,10)
rows=[]
for r in csv.DictReader(open('third/ASK.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    rows.append(dict(src=r['id'],page=r['page'],line=r['line'],shown=r['numbers_of_the_line'],opts=r['options'].split(' / ')))
for i,c in enumerate(ctrl,1):
    rows.append(dict(src=f'C{i:02d}',page=c['page'],line=c['line'],shown=c['shown'],opts=[c['num'],'x'+c['num']],answer=c['value']))
rnd.shuffle(rows)
with open('fourth/ASK.tsv','w') as q, open('fourth/KEY.tsv','w') as k:
    q.write('id\tpage\tline\tnumbers_of_the_line\toptions\n'); k.write('id\tsource\tcontrol_answer\n')
    for i,r in enumerate(rows,1):
        o=list(r['opts']); rnd.shuffle(o)
        q.write(f"P{i:03d}\t{r['page']}\t{r['line']}\t{r['shown']}\t{' / '.join(o)}\n"); k.write(f"P{i:03d}\t{r['src']}\t{r.get('answer','')}\n")
print(len(rows))
