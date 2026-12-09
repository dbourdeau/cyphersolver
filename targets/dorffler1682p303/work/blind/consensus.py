import re,difflib,sys,hashlib
def load(p):
    d={};cur=None
    for l in open(p):
        l=l.rstrip('\n')
        if l.startswith('## '): cur=l[3:].strip()
        elif l.startswith('D:') and cur and re.match(r'R\d+',cur): d[cur]=l[2:].strip()
    return d
CL=r'\{[^}]*[A-Za-zäöüßÄÖÜ][^}]*\}'
def toks(s):
    out=[]
    for part in re.split('('+CL+')',s):
        if re.fullmatch(CL,part): out.append(('c',part)); continue
        for t in re.split(r'[.\s,]+',part):
            if t: out.append(('n',t))
    return out
def alts(t):
    """ordered list of whole-number readings of a token, most likely first"""
    t=t.strip('^')
    if t.startswith('~'): return ['~'+a+'~' for a in alts(t.strip('~'))]
    m=re.fullmatch(r'\{([^}]*)\}',t)
    if m: return m.group(1).split('/')
    res=['']
    for p in re.split(r'(\{[^}]*\})',t):
        opts=p[1:-1].split('/') if p.startswith('{') else [p]
        res=[a+b for b in opts for a in res] if False else [a+b for a in res for b in opts]
    # order: primary first (all-first choices), then the others in reader's order
    return list(dict.fromkeys(res))
A,B,C=load('A/T.txt'),load('B/T.txt'),load('C/T.txt')
out=[];notes=[]
for k in A:
    ta=toks(A[k]); a=[alts(t) for typ,t in ta if typ=='n']
    others=[]
    for name,R in (('B',B),('C',C)):
        if k not in R: continue
        r=[alts(t) for typ,t in toks(R[k]) if typ=='n']
        sm=difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in r],autojunk=False)
        m=[None]*len(a)
        for op,i1,i2,j1,j2 in sm.get_opcodes():
            if i2-i1==j2-j1:
                for n in range(i2-i1): m[i1+n]=r[j1+n]
            else: notes.append(f"{k}: reader {name} has {j2-j1} group(s) where A has {i2-i1} at position {i1+1}: A {['/'.join(x) for x in a[i1:i2]]} {name} {['/'.join(x) for x in r[j1:j2]]}")
        others.append(m)
    res=[]
    for i,x in enumerate(a):
        votes=[x[0]]+[m[i][0] for m in others if m[i]]
        best=max(dict.fromkeys(votes),key=lambda v:(votes.count(v),-votes.index(v)))
        allalts=list(dict.fromkeys([best]+x+[y for m in others if m[i] for y in m[i]]))
        allalts=[y for y in allalts if y!='3?' and '?' not in y] or [best]
        res.append('/'.join(allalts))
    it=iter(res); line=[]
    for typ,t in ta:
        line.append(t if typ=='c' else next(it))
    s=''
    for j,x in enumerate(line):
        if x.startswith('{'): s+=' '+x+' '
        else: s+=('.' if s and not s.endswith(' ') else '')+x
    out.append(f"{k} | {s.strip()}")
text="\n".join(out)+"\n"
if '--write' in sys.argv: open('consensus.txt','w').write(text)
print(text); print('\n'.join(notes)); print(sum(l.count('/') and len([t for t in re.split(r'[.\s]+',l.split('|')[1]) if '/' in t and not t.startswith('{')]) for l in out),'places with alternatives')
