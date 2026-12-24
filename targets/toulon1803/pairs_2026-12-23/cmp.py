import sys,difflib,re
def rd(p): return [t for l in open(p) if not l.startswith('#') for t in l.split()]
a=rd(sys.argv[1]); b=rd(sys.argv[2])
num=lambda t:re.match(r'\d+',t).group() if re.match(r'\d+',t) else t
sm=difflib.SequenceMatcher(None,[num(x) for x in a],[num(x) for x in b],autojunk=False)
pairs=[]
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal' or (op=='replace' and i2-i1==j2-j1): pairs+=list(zip(range(i1,i2),range(j1,j2)))
    else: print('GAP',op,a[i1:i2],b[j1:j2],'@',i1)
ok=sum(a[i]==b[j] for i,j in pairs); n=sum(num(a[i])==num(b[j]) for i,j in pairs)
print('groupes',len(a),len(b),'alignes',len(pairs),'identiques',ok,'chiffres identiques',n)
for i,j in pairs:
    if a[i]!=b[j]: print(i+1,a[i],b[j])
