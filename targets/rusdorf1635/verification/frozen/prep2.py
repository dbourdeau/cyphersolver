import re,random,json
t=open('copie-A.txt').read()
key={}
for l in open('cle-lettres.tsv'):
    if l[0]!='#':
        a,b,c=l.rstrip().split('\t');key[int(a)]='' if b=='-' else b
C=sorted({m for m in re.findall(r'\{(\d{3,4})\}',t)})
lab=[f"{a}{b}" for a in 'BDFGHKLMNPQRTVWX' for b in 'aeiou'];random.Random(7).shuffle(lab)
M=dict(zip(C,lab));json.dump(M,open('etiquettes.json','w'),indent=1)
def f(m):
    if m[1] in M:return '<'+M[m[1]]+'>'
    return '«'+''.join(key.get(int(x),'?') for x in m[1].split('.') if x)+'»'
o=re.sub(r'\{([\d.]+)\}(\(\?\))?',f,t);o=re.sub(r'@v\d+\n','',o)
open('entree-lecteur-codes.txt','w').write(o);print(len(C),o[:600])
