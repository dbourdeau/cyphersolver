"""simple_systems.py GREEK_TEXT RUSSIAN_DIR : tries the classic simple systems on the short texts of this sweep.
Best trigram score over all systems for the text, against the same for 2,000 shuffles of its letters, and against real text put
through one of the systems (positive control)."""
import re,sys,glob,random,unicodedata,math,collections
sys.stdout.reconfigure(encoding='utf8')
def strip(t): return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))
G='αβγδεϛζηθικλμνξοπϙρστυφχψωϡ'
gt=re.sub('[^α-ω]','',strip(open(sys.argv[1],encoding='utf8').read()).replace('ς','σ'))
R='абвгдежзиклмнопрстуфхцчшщъыьэюя'
fix={'ѣ':'е','і':'и','ѵ':'и','й':'и','ѳ':'ф','ё':'е','ѡ':'о','ꙋ':'у','ꙑ':'ы','ѧ':'я'}
rt=''.join(open(f,encoding='utf8').read() for f in glob.glob(sys.argv[2]+'/*.txt')).lower()
rt=re.sub('[^'+R+']','',''.join(fix.get(c,c) for c in rt))
def model(t,A):
    c3=collections.Counter(zip(t,t[1:],t[2:])); c2=collections.Counter(zip(t,t[1:])); c1=collections.Counter(t); n=len(t)
    def sc(s):
        v=0
        for a,b,c in zip(s,s[1:],s[2:]):
            p1=(c1[c]+.5)/(n+15); p2=(c2[b,c]+3*p1)/(c1[b]+3); v+=math.log((c3[a,b,c]+3*p2)/(c2[a,b]+3))
        return v/(len(s)-2)
    return sc
def greek():
    S={}
    rev=dict(zip(G,G[:9][::-1]+G[9:18][::-1]+G[18:][::-1])); S['numeral reversal']=rev
    L='αβγδεζηθικλμνξοπρστυφχψω'
    S['clear']={c:c for c in L}; S['atbash']=dict(zip(L,L[::-1]))
    S['halves']=dict(zip(L,L[12:]+L[:12]))
    for k in range(1,24): S['shift%d'%k]={c:L[(i+k)%24] for i,c in enumerate(L)}
    return S
def slav():
    a,b='бвгджзклмн','щшчцхфтсрп'; lit={**dict(zip(a,b)),**dict(zip(b,a))}
    S={'clear':{c:c for c in R},'litorea':{c:lit.get(c,c) for c in R},'atbash':dict(zip(R,R[::-1]))}
    num='авгдезиклмнопрстуфхц'; 
    for k in range(1,len(R)): S['shift%d'%k]={c:R[(i+k)%len(R)] for i,c in enumerate(R)}
    return S
def best(s,S,sc):
    out=[]
    for n,m in S.items():
        p=''.join(m.get(c,'?') for c in s); out+=[(sc(p),n,p),(sc(p[::-1]),n+' backwards',p[::-1])]
    return max(out)
T=[('Silistra 1','οχσιτζιτμαγιλσ','g'),('Silistra 2','ανζιζεραυτζιαξοε','g'),('Silistra 3','ζεντυαξοε','g'),('Silistra 1-3','οχσιτζιτμαγιλσανζιζεραυτζιαξοεζεντυαξοε','g'),
   ('Birch bark 85','нсетвкашпси','r'),('Birch bark 371','цичзуунунпмиа','r'),('Kyiv 5541','слаинекъспоꙁасс'.replace('ꙁ','з'),'r'),('Kyiv 6097 line 1','втдабехьнетаде','r'),('Kyiv 185','огпилнкзубеитколи','r')]
rng=random.Random(5); MG,MR=model(gt,G),model(rt,R); SG,SR=greek(),slav(); print('corpora',len(gt),len(rt))
for n,s,l in T:
    S,sc,x=(SG,MG,gt) if l=='g' else (SR,MR,rt)
    b=best(s,S,sc); N=2000; q=list(s); hi=0
    for _ in range(N):
        rng.shuffle(q); hi+=best(''.join(q),S,sc)[0]>=b[0]
    ok=0; pc=[]
    for _ in range(200):
        i=rng.randrange(len(x)-len(s)); p=x[i:i+len(s)]; pc.append(sc(p))
    pc.sort()
    print('%-17s %2d letters  best %.2f %-18s %s  shuffles as good: %.1f%%  real text: median %.2f, lowest tenth %.2f'%(n,len(s),b[0],b[1],b[2],100*hi/N,pc[100],pc[20]))
