"""ecarts.py UNITE... : écarts entre les deux copies -> copies/U/ECARTS.txt (ecarts.py du test R9614, plus les trous et formes hors liste communs aux deux)."""
import difflib,re,sys
W='sanchez-11/copies/'
J=lambda s:re.findall(r'\{biffé|\[[^\]]*\]\S*|\^\[|\^\]|\S+',s)
def L(p):
    d={}
    for l in open(p,encoding='utf-8'):
        m=re.match(r'(\d+[rv]\.\d\d)\s*(.*)',l)
        if m: assert m[1] not in d,(p,m[1]); d[m[1]]=J(m[2].replace('ç','c'))
    return d
for u in sys.argv[1:]:
    a,b=L(W+u+'/c1/COPIE.txt'),L(W+u+'/c2/COPIE.txt'); assert set(a)==set(b),(u,set(a)^set(b)); o=[];eq=tot=0
    for r in a:
        x=[t.rstrip('?') for t in a[r]];y=[t.rstrip('?') for t in b[r]]
        for op,i,j,k,l in difflib.SequenceMatcher(None,x,y,False).get_opcodes():
            tot+=max(j-i,l-k)
            if op=='equal':
                eq+=j-i
                for q in range(j-i):
                    if x[i+q][0]!='=' and ((a[r][i+q].endswith('?') and b[r][k+q].endswith('?')) or x[i+q][0]=='['): o.append('%s | après « %s » | douteux dans les deux : %s | avant « %s »'%(r,' '.join(a[r][max(0,i+q-3):i+q]),a[r][i+q],' '.join(a[r][i+q+1:i+q+4])))
            elif not all(t[0]=='=' for t in x[i:j]+y[k:l]): o.append('%s | après « %s » | 1: %s | 2: %s | avant « %s »'%(r,' '.join(a[r][max(0,i-3):i]),' '.join(a[r][i:j]) or '(rien)',' '.join(b[r][k:l]) or '(rien)',' '.join(a[r][j:j+3])))
    print(u,'accord',eq,tot,'%.1f %%'%(100*eq/tot),'à trancher',len(o)); open(W+u+'/ECARTS.txt','w').write(''.join('%02d | %s\n'%(i+1,z) for i,z in enumerate(o)))
