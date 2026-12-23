"""Second key, later than the measure: the frozen program apprendre.py on its 48 images plus images 33-39 and 53-71."""
import sys,os,glob,re,collections
H=os.path.dirname(os.path.abspath(__file__));S=os.path.dirname(H);V=os.path.dirname(S)
sys.path.insert(0,os.path.join(V,'outils'))
import apprendre as A
def load2(files):
    docs=[];cur=None;last=None;new=False
    for f in sorted(files):
        for l in open(f,encoding='utf8'):
            l=l.strip()
            if l.startswith('# NOUVELLE DEPECHE'):new=True
            if not l or l[0]=='#':continue
            if l[0]=='@':
                n=int(re.search(r'\d+',l).group())
                if last is None or n-last>1:new=True
                last=n;tag=l;continue
            if '|' not in l:print('IGN',f,l,file=sys.stderr);continue
            a,b=l.split('|',1)
            gs=[(re.sub(r'\D','',g),'?' in g) for g in b.split()]
            bad=[g for g in gs if not re.fullmatch(r'[123]\d{3}',g[0]) or int(g[0])>3400]
            if bad:print('HORS',f,bad,file=sys.stderr)
            gs=[g for g in gs if g not in bad]
            if new:cur=[];docs.append(cur);new=False
            cur.append((tag,re.findall(r'[a-z0-9]+',A.norm(a)),gs))
    return docs
if __name__=='__main__':
    D=A.load(glob.glob(V+'/paires/v*.txt'));E=load2(glob.glob(S+'/paires/v*.txt'))
    print('blocs',len(D),len(E),[sum(len(x[2]) for x in d) for d in E])
    R,C=A.train(D+E);K=A.key(C)
    with open(S+'/alignements-2.tsv','w') as f:
        for r in R:
            for x in r:f.write('\t'.join(map(str,x)).rstrip()+'\n')
    with open(S+'/cle-2.tsv','w') as f:
        f.write('groupe\tgrade\tvaleur\taccord\toccurrences\tautres\n')
        for g in sorted(K):
            q,s,k,n,c=K[g];f.write(f"{g}\t{q}\t{s or '(nul)'}\t{k}\t{n}\t{'; '.join(f'{a or chr(8709)}:{b}' for a,b in sorted(c.items(),key=lambda x:-x[1]) if a!=s)}".rstrip()+'\n')
    print('groupes',sum(len(r) for r in R),'cle',len(K),collections.Counter(v[0] for v in K.values()))
