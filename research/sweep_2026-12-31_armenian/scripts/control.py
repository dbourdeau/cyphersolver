"""Control for the two readings of 1295 and 1296. usage: control.py COLOPHON_TEXT...  (OCR text of printed colophon volumes)
Letter trigram model of the colophons; score of the reading against shuffles and against the other systems."""
import sys,re,math,random,collections
from arm_tables import A,T,fence
t=''.join(re.sub('[^ա-ֆև]','',open(f,errors='replace').read().lower().replace('և','եւ')) for f in sys.argv[1:])
t=''.join(c for c in t if c in A); C=collections.Counter(t[i:i+3] for i in range(len(t)-2)); B=collections.Counter(t[i:i+2] for i in range(len(t)-1))
def sc(s):
    s=''.join(c for c in s if c in A); return sum(math.log((C[s[i:i+3]]+.05)/(B[s[i:i+2]]+1.8)) for i in range(len(s)-2))/(len(s)-2)
def test(name,s,f,n=20000):
    random.seed(1); r=sc(f(s)); w=0; top=-99
    for _ in range(n):
        x=list(s); random.shuffle(x); v=sc(f(''.join(x))); w+=v>=r; top=max(top,v)
    print(f'{name}: {f(s)}  score {r:.2f}; raw text {sc(s):.2f}; shuffles at or above {w}/{n}, best {top:.2f}')
print('model letters',len(t))
def fe(s): return fence(s).replace('և','եւ')
test('1296 line 1',"իխնակւդդրսնաևդուիա"+"շասրաաջիքըկլզրղյշյ",fe)
test('1296 line 2',"իխնդրասկրաեդսպոսղազիսենադթկրադիէ",fe)
s='իզչշիլշբլցշցվհլքշմժվմբզլսչի'; t3=T['swap 1-10,100-1000']
test('1295',s,lambda x:''.join(t3[c] for c in x))
for n,q in T.items(): print('   1295 under',n,round(sc(''.join(q[c] for c in s)),2))
s='յքցրցչվ'
for n,q in T.items(): print('   6333 under',n,''.join(q[c] for c in s),round(sc(''.join(q[c] for c in s)),2))
