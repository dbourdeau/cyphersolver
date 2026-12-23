import re,random,sys,difflib
W=sys.argv[1]
key=dict(l.rstrip('\n').split('\t')[:2] for l in open(W+'/frozen/key.tsv') if l.strip() and l[0]!='#')
G=dict(l.rstrip('\n').split('\t') for l in open(W+'/lecteurs/GLOSES-2r.tsv') if l[0]=='Q')
n=lambda s:re.sub('[^a-z]','',s.lower().replace('v','u').replace('j','i'))
C={}
for l in open(W+'/lecteurs/C.txt'):
    q,t=l.rstrip('\n').split('\t'); t=re.sub(r'\{[^}]*\}|\([^)]*\)','',t).replace('?','')
    C[q]=re.sub(r'\b4 o\b','40',re.sub(r'\b1 2\b','12',t)).split()
def ev(k,show=0):
    M=T=0
    for q,g in G.items():
        a=n(''.join(k.get(x,'') for x in C[q])); b=n(g); m=sum(x.size for x in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks()); M+=m; T+=len(a)+len(b)
        if show: print(q,a,'|',b,round(2*m/(len(a)+len(b)),2))
    return 2*M/T
s=ev(key,1); r=random.Random(22121490); ks=list(key); vs=[key[k] for k in ks]; w=[]
for _ in range(2000): v=vs[:]; r.shuffle(v); w.append(ev(dict(zip(ks,v))))
m=sum(w)/2000; sd=(sum((x-m)**2 for x in w)/2000)**.5
tk=[x for q in G for x in C[q]]
print(f'similarity {s:.3f} controls mean {m:.3f} sd {sd:.3f} best {max(w):.3f} z {(s-m)/sd:.1f}; tokens {len(tk)}, in key {sum(x in key for x in tk)/len(tk):.3f}')
