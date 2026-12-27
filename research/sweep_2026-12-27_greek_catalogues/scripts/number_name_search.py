import sys,re,unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding='utf8')
v=dict(zip('αβγδεϛζηθικλμνξοπϟρστυφχψωϡ',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800,900])); v['ς']=200
def st(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
C=Counter()
for f in sys.argv[2:]:
    for w in re.findall(r'[α-ωϛϟϡ]+',st(open(f,encoding='utf8',errors='replace').read())): C[w]+=1
# add genitives of names in -ος,-ης,-ας,-ιος
D=Counter(C)
for w,n in C.items():
    if len(w)>4:
        if w.endswith('ος') or w.endswith('ης'): D[w[:-2]+'ου']+=0; 
        if w.endswith('ης'): D[w[:-1]]+=0
        if w.endswith('ας'): D[w[:-1]]+=0; D[w[:-2]+'ου']+=0; D[w[:-2]+'α']+=0
        if w.endswith('ων'): D[w+'ος']+=0; D[w[:-2]+'ονος']+=0
        if w.endswith('ευς'): D[w[:-3]+'εως']+=0
for t in map(int,sys.argv[1].split(',')):
    r=[(n,w) for w,n in D.items() if len(w)>3 and all(c in v for c in w) and sum(v[c] for c in w)==t]
    r.sort(reverse=True); print(t,len(r),' '.join(f'{w}({n})' for n,w in r[:150])); print()
tot=sum(1 for w in D if len(w)>3); print('vocabulary',tot)
