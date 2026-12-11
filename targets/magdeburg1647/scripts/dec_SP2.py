import sys,re
P="az bs cq de fn go hu ir ky lt mx pw".split()
K={}
for a,b in P: K[a]=b;K[b]=a
K['j']='?' 
def dec(w): return ''.join(K.get(c.lower(),c) for c in w)
def words(path):
    out=[];carry=''
    for line in open(path,encoding='utf-8'):
        if line.startswith('#'): continue
        s=re.sub(r'\{[^}]*\}',' ',line); s=re.sub(r'\[[^\]]*\]',' ',s)
        toks=s.split()
        for i,t in enumerate(toks):
            t=t.strip('?:.,()').replace('?','')
            if not t or not re.search('[a-z]',t): continue
            if carry: t=carry+t.lstrip('-'); carry=''
            if i==len(toks)-1 and line.rstrip().endswith('-'):
                carry=t.rstrip('-'); continue
            out.append(t)
    return out
if __name__=='__main__':
    ws=words(sys.argv[1])
    for w in ws: print(w, dec(w), sep='\t')
    print('# cipher words:',len(ws))
