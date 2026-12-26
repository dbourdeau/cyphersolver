"""add_fresh.py R3 MAP : add the fresh blind reader's readings (one round) as whole-word alternatives; base M3 > M > S; writes M3_<id>.txt."""
import re,sys,os
sys.path.insert(0,'code'); from tiers import prep
R={}
for l in open(sys.argv[1]):
    c=[x.strip() for x in l.split('|')]
    if len(c)>=2 and re.match(r'W\d{3}$',c[0]) and c[1] and not c[1].lower().startswith(('not found','?','unread','illegible')):
        rd=re.sub(r'\(\+[^)]*\)','',c[1]).replace(' ','').replace('ÿ','y').replace('Ÿ','Y')
        rd=re.sub(r'(?<!\[)ij(?![^\[]*\])','y',rd)
        R[int(c[0][1:])]=rd
mp=[l.split() for l in open(sys.argv[2]) if l.strip()]
add={}
for i,(id,n) in enumerate(mp,1):
    if i in R: add.setdefault(id,{})[int(n)]=R[i]
for id,d in add.items():
    src=[p for p in (f'settled/M3_{id}.txt',f'settled/M_{id}.txt',f'settled/S_{id}.txt') if os.path.exists(p)][0]
    s=prep(open(src).read()); k=0; out=[]
    for line in s.split('\n'):
        if line.lstrip().startswith(('#','^')) or '{' not in line: out.append(line); continue
        b,h,c=line.partition('#')
        def rep(m):
            global k; k+=1
            w=m.group(1); y=d.get(k)
            if not y or y.lower()==w.lower(): return m.group(0)
            if w.startswith('(') and w.endswith(')') and w.count('(')==1: return '{'+w[:-1]+'|'+y+')}'
            return '{('+w+'|'+y+')}'
        out.append(re.sub(r'\{([^}]*)\}',rep,b)+h+c)
    open(f'settled/M3_{id}.txt','w').write('# fresh blind reader (fresh/R3.txt) added as alternatives by code/add_fresh.py\n'+'\n'.join(out))
    print(id,len(d))
