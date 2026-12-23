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
H={"H1 C11b":("B {Q|7} V V {I|W} N r X","barney"),"H2 C02d":("A {Q|7} V u c A","servant")}
rng=random.Random(1588)
for k,(row,w) in H.items():
    d=dist(w,sets(row,S)); near=sorted(((dist(x,sets(row,S)),-f,x) for x,f in lex.items() if abs(len(x)-len(row.split()))<=d))
    near=[(a,x,-f) for a,f,x in near if a<=d]
    c=0; ks=list(S)
    for _ in range(200):
        v=[S[a] for a in ks]; rng.shuffle(v); c+= dist(w,sets(row,dict(zip(ks,v))))<=d
    same=sorted(x for x in lex if len(x)==len(w)); t=sum(dist(x,sets(row,S))<=d for x in rng.sample(same,200))
    print(k,w,"distance",d,"| clés permutées",c,"/200 | mots témoins",t,"/200 | lexique <=d:",len(near),near[:60])
U={"C01 R8490":"c V N 8 S","C02d R8490":"L U N 8 7 A","C03g":"X d + c u 8 7","C05c":"D 7 Y N O E","C12d":"B R c w 7 A","C13a":"A d N","C13c":"X c V I w 7","C15":"V Q I N A L c V A",
"C06d' R8496":"W {U|v} u 8 R","C08b":"A V r A {7|T} V {P|Y}","C10a":"F L {Q|7} 8 E"}
for k,row in U.items():
    L=sets(row,S); r=sorted((dist(x,L),-f,x) for x,f in lex.items() if abs(len(x)-len(L))<=1)
    print(k,row,[(a,x,-f) for a,f,x in r if a<=1][:40])
