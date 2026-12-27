# MIT licence. Strict word count for R1119_reading.txt (README Conventions: a word with any [ ] mark is a hole; {clear} words are not counted).
import re,sys
p=sys.argv[1] if len(sys.argv)>1 else 'R1119_reading.txt'
tot=holes=0; per={}; prev_hole=[False]
for ln in open(p,encoding='utf-8'):
    if ln.startswith('#') or ':' not in ln: continue
    lab,b=ln.split(':',1)
    b=re.sub(r'\{[^}]*\}',' ',b)
    b=re.sub(r'\[La Mta del Re de Napoli\]','[NAME]',b)
    w=[x for x in b.split() if not x.startswith('=')]; h=[x for x in w if '[' in x]
    # a word broken across rows ends with '=' on the first row and is counted there; its second half (starting '=') carries its marks
    cont=[x for x in b.split() if x.startswith('=')]
    if cont and per:
        last=list(per)[-1]
        if any('[' in x for x in cont) and not prev_hole[0]: holes+=1; per[last]=(per[last][0],per[last][1]+1)
    per[lab]=(len(w),len(h)); tot+=len(w); holes+=len(h)
    prev_hole[0]=bool(w) and w[-1].endswith('=') and '[' in w[-1]
for k,(n,h) in per.items(): print(k,'words',n,'holes',h,'read',n-h)
print('TOTAL words',tot,'holes',holes,'read',tot-holes,'share %.3f'%((tot-holes)/tot))
