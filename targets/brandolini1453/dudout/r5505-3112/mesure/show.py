"""Key output, line by line. Nothing is edited. '?' = sign without a value; (..) = clear words; names in capitals; ~~..~~ cancelled by the sheet's star rule."""
import os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import measure as m
v,k=m.load_key()
toks=[]
for l in open(sys.argv[1],encoding='utf-8'):
    g=re.match(r'(L\d\d)\s+(.*)',l.rstrip())
    if g:
        for t in re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+',g[2]): toks.append((g[1],t[:-2] if t.endswith('~?') else t))
skip=set()
for i,(n,t) in enumerate(toks):
    if t=='*':
        j=i+1
        while j<len(toks) and toks[j][1] not in('*','A'): j+=1
        if j<len(toks) and toks[j][1]=='A': skip|=set(range(i,j+1))
cur=None; out=[]
for i,(n,t) in enumerate(toks):
    if n!=cur: out.append(n+' '); cur=n
    if t[0]=='{': s=' ('+t[1:-1]+') '
    elif t in('/','|'): s='/'
    elif t in v: s=v[t].upper().join('  ') if k[t]=='word' and t!='q' else ' ET ' if t=='q' else v[t] if v[t] else '.'
    else: s='?'
    if i in skip: s='~'+s.strip()
    out.append(s)
print(re.sub(r'(?=L\d\d )','\n',''.join(out)).strip())
