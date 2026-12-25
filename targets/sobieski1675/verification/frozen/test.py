import json,re,random,difflib
K=json.load(open('cle-v194.json'))
A=[l.split() for l in open('n53-lecture-A.txt') if l[0]!='#']
B=[]
for l in open('n53-lecture-B.txt'):
    if l[0]=='#' or not l.strip():continue
    l=re.sub(r'\[[^\]]*\]','',l)
    B.append(re.findall(r'\b[0-9x]{2}\b\??|\b1675\b',l))
print('lignes',len(A),len(B))
ta=ok=0
fa=[t.split(':')[0].rstrip('?') for l in A for t in l if '1675' not in t]
fb=[t.rstrip('?') for l in B for t in l if t!='1675']
sm=difflib.SequenceMatcher(None,fa,fb,autojunk=False)
print('A',len(fa),'B',len(fb),'identiques',sum(m.size for m in sm.get_matching_blocks()))
for o in sm.get_opcodes():
    if o[0]!='equal':print(o,fa[max(0,o[1]-3):o[2]+3],fb[max(0,o[3]-3):o[4]+3])
P=[]
for i,l in enumerate(A):
    for j,t in enumerate(l):
        n,g=t.split(':');n=n.rstrip('?')
        if g in '-?':continue
        P.append((n,g))
        if K.get(n)!=g:print('ecart ligne',i+1,'pos',j+1,n,'cle',K.get(n),'glose',g)
s=lambda k:sum(k.get(n)==g for n,g in P)/len(P)
print('mesure',s(K),sum(K.get(n)==g for n,g in P),len(P))
r=random.Random(1675);v=list(K.values());w=[]
for _ in range(200):
    x=v[:];r.shuffle(x);w.append(s(dict(zip(K,x))))
print('temoins max',max(w),'moy',sum(w)/200)
for l in A:print(''.join(K.get(t.split(':')[0].rstrip('?'),'<'+t.split(':')[0]+'>') for t in l))
