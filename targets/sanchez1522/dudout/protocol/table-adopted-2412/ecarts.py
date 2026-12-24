import difflib,re
def L(p):
    d={}
    for l in open(p,encoding='utf-8'):
        m=re.match(r'(\d+[rv]\.\d\d)\s*(.*)',l)
        if m: d[m[1]]=re.findall(r'\{biffé|\[[^\]]*\]\??|\^\[|\^\]|\S+',m[2])
    return d
a,b=L('R9614_COPIE-1.txt'),L('R9614_COPIE-2.txt'); assert set(a)==set(b),set(a)^set(b)
o=[];eq=tot=0
for r in sorted(a,key=lambda r:(r[:3],r[3],r[5:])):
    x=[t.rstrip('?') for t in a[r]];y=[t.rstrip('?') for t in b[r]]
    for op,i,j,k,l in difflib.SequenceMatcher(None,x,y,False).get_opcodes():
        tot+=max(j-i,l-k)
        if op=='equal':
            eq+=j-i
            for q in range(j-i):
                if a[r][i+q].endswith('?') and b[r][k+q].endswith('?'): o.append('%s | après « %s » | douteux dans les deux : %s | avant « %s »'%(r,' '.join(a[r][max(0,i+q-3):i+q]),a[r][i+q],' '.join(a[r][i+q+1:i+q+4])))
        else: o.append('%s | après « %s » | 1: %s | 2: %s | avant « %s »'%(r,' '.join(a[r][max(0,i-3):i]),' '.join(a[r][i:j]) or '(rien)',' '.join(b[r][k:l]) or '(rien)',' '.join(a[r][j:j+3])))
print(eq,tot,'%.1f'%(100*eq/tot),len(o)); open('R9614_ECARTS.txt','w').write(''.join('%02d | %s\n'%(i+1,z) for i,z in enumerate(o)))
