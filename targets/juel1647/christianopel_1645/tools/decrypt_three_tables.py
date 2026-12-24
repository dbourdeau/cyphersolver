import sys,re
IDX={**dict.fromkeys((8,9,10),'I'),**dict.fromkeys((11,12,13),'II'),**dict.fromkeys((62,63,64),'III')}
S={'I':{},'II':{},'III':{}}
for l in open(sys.argv[1],encoding='utf8'):
    f=l.rstrip('\n').split('\t')
    if f[0] in S and f[2]!='?': S[f[0]][int(f[1])]=f[2]
t=None;o=[]
txt=' '.join(l.strip() for l in open(sys.argv[2],encoding='utf8') if not l.startswith('# '))
for w in re.findall(r'\{[^}]*\}|\S+',txt):
    if w[0]=='{': o.append(' <'+w[1:-1]+'> '); continue
    if w=='/' : continue
    m=re.match(r'(\d+)(?:\|(\d+))?',w)
    if not m: o.append(' '+w+' '); continue
    n=int(m.group(1))
    if n in IDX: t=IDX[n]; o.append('.'); continue
    if n>64: o.append(f' [{n}] '); continue
    v=S.get(t,{}).get(n,f'({n})')
    if m.group(2): v='{'+v+'|'+S.get(t,{}).get(int(m.group(2)),'?')+'}'
    o.append(v)
print(''.join(o))
