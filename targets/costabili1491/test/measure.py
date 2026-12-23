import difflib,random,re,sys
K={}
for l in open('key_v1b.tsv').read().splitlines()[1:]:
    f=l.split('\t'); K[f[0]]=f[1]
def norm(s):
    s=re.sub('[^a-z]','',s.lower()).replace('v','u').replace('j','i').replace('y','i').replace('h','')
    return re.sub(r'(.)\1+',r'\1',s)
toks=[]
for l in open(sys.argv[1]):
    m=re.match(r'\s*(\d+):(.*)',l)
    if not m: continue
    r=re.sub(r'\{clear\}|\[covered\]',' | ',m[2]).split()
    toks.append((m[1],[re.sub(r'\?$','',t) for t in r]))
def key(t):
    return t[:-1] if t in('8=','b=','d=') else t
def dec(K,show=False):
    out=[]
    for n,r in toks:
        s=''
        for t in r:
            t=key(t)
            if t=='|': s+=' '
            elif t in K and not K[t].startswith('['): s+=K[t]
            else: s+=(K.get(t,'['+t+']') if show else '')
        out.append(n+': '+re.sub(' +',' ',s).strip() if show else s)
    return out
ref=norm(open('ref_v2998.txt').read())
def score(K):
    a=norm(''.join(dec(K))); m=difflib.SequenceMatcher(None,a,ref,False).get_matching_blocks()
    return 2*sum(x.size for x in m)/(len(a)+len(ref)),len(a)
print('\n'.join(dec(K,True)))
s,n=score(K); rnd=random.Random(1491); L=[k for k in K if not K[k].startswith('[')]; c=[]
for _ in range(200):
    v=[K[k] for k in L]; rnd.shuffle(v); k2=dict(K); k2.update(zip(L,v)); c.append(score(k2)[0])
print(f'agreement {s:.3f} decoded {n} ref {len(ref)}; controls best {max(c):.3f} mean {sum(c)/200:.3f}; signs {sum(t!="|" for _,r in toks for t in r)}; PASS={s>=.85 and s>=max(c)+.30}')
