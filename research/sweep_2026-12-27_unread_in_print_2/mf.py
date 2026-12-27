# simple systems on the three notes printed by Montfaucon 1708 p. 288; score = Greek letter pairs, control = shuffled letters
import re,math,random,unicodedata,collections
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c)); return s.replace('ς','σ')
A24='αβγδεζηθικλμνξοπρστυφχψω'; A27='αβγδε6ζηθικλμνξοπ9ρστυφχψω0'
txt=''
for f in('catalogue-des-manuscrits-grecs-2-le-fonds-coislin','CatalogiCodicumManuscriptorumBiblioth_201406','b30455911_0001'):
    txt+=norm(open('cat/%s.txt'%f,encoding='utf8',errors='replace').read())
W=re.findall('[%s]{2,}'%A24,txt); print('greek letters',sum(map(len,W)))
C=collections.Counter(); U=collections.Counter()
s=''.join(W)
for a,b in zip(s,s[1:]): C[a+b]+=1; U[a]+=1
def sc(x):
    x=''.join(c for c in x if c in A24); return sum(math.log((C[a+b]+.5)/(U[a]+12)) for a,b in zip(x,x[1:]))/max(1,len(x)-1)
def variants(t):
    for name,A in(('24',A24),('27',A27)):
        n=len(A)
        for d in(1,-1):
            for k in range(n):
                M={c:A[(d*i+k)%n] for i,c in enumerate(A)}; yield '%s d%d k%d'%(name,d,k),''.join(M.get(c,'.') for c in t)
    M={}
    for blk in('αβγδε6ζηθ','ικλμνξοπ9','ρστυφχψω0'):
        for i,c in enumerate(blk): M[c]=blk[8-i]
    yield 'numeral reversal',''.join(M.get(c,'.') for c in t)
def best(t):
    r=[]
    for n,x in variants(t):
        for dr,y in(('fwd',x),('back',x[::-1])): r.append((sc(y),n,dr,y))
    return sorted(r,reverse=True)
T={'Laur (Manuel)':'ψδασρναπτκ6τυπλ','Regius 1877':'ωανφφπυσρβωτφδβαηδρωηεσθνφφκχ','Basil+Greg':'ψεψψφφ'}
random.seed(1)
for k,t in T.items():
    b=best(t); 
    ctl=[]
    for _ in range(300):
        l=list(t); random.shuffle(l); ctl.append(best(''.join(l))[0][0])
    print(k,len(t),'p=%.3f'%(sum(c>=b[0][0] for c in ctl)/300)); [print('   %.2f %s %s %s'%x) for x in b[:5]]
print('typical real Greek of 29 letters: %.2f'%(sum(sc(s[i:i+29]) for i in range(5000,400000,4000))/99))
