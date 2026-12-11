import re,sys,difflib
def load(p):
    d={};cur=None
    for l in open(p):
        l=l.rstrip('\n')
        if l.startswith('## '): cur=l[3:].strip(); continue
        if l.startswith('D:') and cur and cur!='NOTES': d[cur]=l[2:].strip()
    return d
def groups(s):
    s=re.sub(r'"[^"]*"',' ',s)
    return [t for t in s.split() if re.search(r'[\d?]',t)]
a,b=load(sys.argv[1]),load(sys.argv[2])
tot=agree=0
for k in a:
    if k not in b: print('MISSING in B',k); continue
    ga,gb=groups(a[k]),groups(b[k])
    sm=difflib.SequenceMatcher(None,ga,gb,autojunk=False)
    diffs=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': agree+=i2-i1; tot+=i2-i1
        else: tot+=max(i2-i1,j2-j1); diffs.append(f"  @{i1+1}: A {' '.join(ga[i1:i2]) or '-'}  |  B {' '.join(gb[j1:j2]) or '-'}")
    if diffs: print(k,f'(A {len(ga)}, B {len(gb)})'); print('\n'.join(diffs))
for k in b:
    if k not in a: print('MISSING in A',k)
print('agree',agree,'of',tot)
