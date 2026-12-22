import random,re,csv
S=dict(p.split() for p in "A st;B b;+ b;7 ea;Q a;U a;v a;r ea;T te;E e;V r;Y rym;u uv;c oae;R o;d o;Z o;I i;N n;n ts;X xyic;W w;8 c;O d;D d;G g;F f;L lp;P p;h h;S h;w k;M m".split(";"))
def sets(row,K): return [set("".join(K.get(s,"") for s in t.strip("{}").split("|"))) for t in row.split()]
def dist(w,L):
    p=list(range(len(L)+1))
    for i,c in enumerate(w,1):
        q=[i]
        for j,s in enumerate(L,1): q.append(min(p[j]+1,q[j-1]+1,p[j-1]+(c not in s)))
        p=q
    return p[-1]
lex={}
for l in open("wordfreq.tsv"):
    a=l.split("\t")
    if len(a)==2 and re.fullmatch("[a-z]{4,}",a[0]): lex[a[0]]=int(a[1])
print("lexique",len(lex))
H={"H4 C08b":("A V r A 7 V A","treters"),"H5 C06d2":("W v u 8 r","wauce"),"H6 C02d R8490":("{L|h} U N {8|D} 7 A","handes"),"H2 forme sarvat":("A Q V u c A","servant")}
rng=random.Random(1588)
for k,(row,w) in H.items():
    d=dist(w,sets(row,S)); near=sorted(((dist(x,sets(row,S)),-f,x) for x,f in lex.items() if abs(len(x)-len(row.split()))<=max(d,1)))
    near=[(a,x,-f) for a,f,x in near if a<=max(d,1)]
    c=0; ks=list(S)
    for _ in range(200):
        v=[S[a] for a in ks]; rng.shuffle(v); c+= dist(w,sets(row,dict(zip(ks,v))))<=d
    same=sorted(x for x in lex if len(x)==len(w)); t=sum(dist(x,sets(row,S))<=d for x in rng.sample(same,200))
    print(k,w,"distance",d,"| clés permutées",c,"/200 | mots témoins",t,"/200 | lexique <=d:",len(near),near[:60])
