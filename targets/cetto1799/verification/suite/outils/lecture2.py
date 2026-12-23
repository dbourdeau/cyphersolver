"""Second reading of images 136-137: the segmentation and status rule of lecture.py, the second key, and the words listed in NEW."""
import os,re,sys,collections
H=os.path.dirname(os.path.abspath(__file__));S=os.path.dirname(H);V=os.path.dirname(S)
sys.path.insert(0,os.path.join(V,'outils'))
import lecture as L
# old token -> new token ; "+" = space inside one counted unit, so that the total stays 447
NEW=[('[3159] que ce','connoître que ce'),('2:[2367]oit','2:adoptoit'),('a [2525]','a éclaté'),('2:[2608]s','2:liés'),('[3174] nécessaire','non+seulement nécessaire')]
W=L.W
for a,b in NEW:
    assert W.count(a)==1,a
    W=W.replace(a,b)
def key(p):
    K={}
    for l in list(open(p))[1:]:
        q=l.rstrip('\n').split('\t');K[q[0]]=(q[1],'' if q[2]=='(nul)' else q[2])
    return K
def run(W,K):
    pages=[]
    for l in open(V+'/cible_136-137_lecteur1.txt'):
        if l[0]=='@':pages.append((l.strip()[1:],[]))
        elif l[0]!='#':pages[-1][1].extend((x[:4],'?' in x) for x in l.split())
    ws=re.split(r'^(@\w+)$',W,flags=re.M)[1:];rows=[];md=[];T=collections.Counter()
    for (t,g),a in zip(pages,ws[1::2]):
        i=0;md.append('\n**'+t+'**\n')
        for line in a.strip().split('\n'):
            o=[]
            for x in line.split():
                m=re.match(r'(\d+):(.*)',x);k,w=(int(m[1]),m[2]) if m else(1,x)
                gs=g[i:i+k];i+=k;vs=[K.get(h[0]) for h in gs];kv='+'.join('?' if v is None else v[1] or '0' for v in vs);gg='+'.join(h[0] for h in gs)
                if w=='.':rows.append((t,gg,'','nul',K.get(gg,('','?'))[1],0));o.append('/');continue
                low=w[0]=='~';w=w.lstrip('~')
                if re.search(r'\[\d{4}\]',w):s='open'
                elif None in vs:s='restored'
                elif low or any(h[1] for h in gs) or any(v[0]!='A' or not v[1] or not L.compat(v[1],w) for v in vs):s='probable'
                else:s='sure'
                q=len(w.split('_'));T[s]+=q;w=w.replace('_',' ').replace('+',' ')
                rows.append((t,gg,w,s,kv,q));o.append({'sure':w,'probable':'*'+w+'*','restored':'{'+w+'}','open':w}[s])
            md.append(' '.join(o)+'  ')
        assert i==len(g),t
    return rows,md,T
if __name__=='__main__':
    r1,_,t1=run(L.W,key(V+'/cle.tsv'));r2,md,t2=run(W,key(S+'/cle-2.tsv'))
    old=[l.rstrip('\n').split('\t') for l in list(open(V+'/lecture.tsv'))[1:]]
    assert [tuple(x) for x in old]==[x[:5] for x in r1],'first reading not reproduced'
    print('before',dict(t1),sum(t1.values()));print('after',dict(t2),sum(t2.values()))
    open(S+'/lecture-2.tsv','w').write('page\tgroups\tword\tstatus\tkey_values\n'+''.join('\t'.join(r[:5]).rstrip()+'\n' for r in r2))
    open(S+'/lecture-2.md','w').write('\n'.join(md)+'\n')
    n=0;tr=collections.Counter()
    with open(S+'/changes.tsv','w') as f:
        f.write('page\tgroups\tword_before\tstatus_before\tvalues_before\tword_after\tstatus_after\tvalues_after\n')
        for a,b in zip(r1,r2):
            if a[2:4]!=b[2:4]:
                f.write('\t'.join(a[:5]+b[2:5])+'\n');tr[a[3]+'->'+b[3]]+=a[5];n+=1
    print('rows changed',n,dict(tr))
