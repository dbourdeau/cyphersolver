"""add_third.py T3FILE MAP : add a third reader's readings as whole-word alternatives (x|y) to settled/M_<id>.txt (or S_), word n of the run order."""
import re,sys,os
t3=[l for l in open(sys.argv[1]) if l.startswith('98A')]
mp=[l.split() for l in open(sys.argv[2]) if l.strip()]
assert len(t3)==len(mp),(len(t3),len(mp))
add={}
for l,(id,n) in zip(t3,mp):
    tail=l.split('|')[-1]; m=re.search(r'word \d+:\s*(\S+)',tail)
    if m:
        tok=m.group(1).strip('.,;').lower()
        if '(' not in tok:
            L=list(tok)
            for pos,al in re.findall(r'letter (\d+) \[([a-z]+)\]',tail.lower()):
                pos=int(pos)
                if 0<pos<=len(L): L[pos-1]='['+''.join(dict.fromkeys(al))+']'
            tok=''.join(L)
        add.setdefault(id,{})[int(n)]=tok
for id,d in add.items():
    f=f'settled/M_{id}.txt' if os.path.exists(f'settled/M_{id}.txt') else f'settled/S_{id}.txt'
    sys.path.insert(0,'code'); from tiers import prep
    s=prep(open(f).read()); k=0; out=[]
    for line in s.split('\n'):
        if line.lstrip().startswith(('#','^')) or '{' not in line: out.append(line); continue
        b,h,c=line.partition('#')
        def rep(m):
            global k; k+=1
            w=m.group(1); y=d.get(k)
            if not y: return m.group(0)
            return '{('+w+'|'+y+')}' if not (w.startswith('(') and w.endswith(')')) else '{'+w[:-1]+'|'+y+')}'
        out.append(re.sub(r'\{([^}]*)\}',rep,b)+h+c)
    open(f'settled/M3_{id}.txt','w').write('# third reader added by code/add_third.py\n'+'\n'.join(out))
    print(id,len(d))
