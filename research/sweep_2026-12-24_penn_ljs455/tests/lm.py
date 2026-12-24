import re,sys,math,struct
from collections import Counter
AL='ابتثجحخدذرزسشصضطظعغفقكلمنهوي'; I={c:i for i,c in enumerate(AL)}
T=str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي'})
def norm(s): return ''.join(c for c in s.translate(T) if c in I)
if __name__=='__main__':
    C=Counter(); src=sys.argv[2]; uni=Counter()
    for f,w in (('jawbari',3),('biruni',1),('baytar',1),('mansuri',1)):
        t=open(f'{src}/{f}.txt').read(); t=t.split('#META#Header#End#')[-1]
        if f=='jawbari': n=len(t); open(sys.argv[1]+'.temoin','w').write(norm(t[n*9//10:])); t=t[:n*9//10]
        t=norm(re.sub(r'ms\w+|PageV\w+|[#~|%]','',t)); print(f,len(t))
        for i in range(len(t)-3): C[t[i:i+4]]+=w
    # log P(d|abc) interpole (repli de Witten-Bell simplifie) ; puis frequences des lettres
    C3=Counter();C2=Counter();C1=Counter();X3=Counter();X2=Counter();X1=Counter()
    for g,k in C.items(): C3[g[:3]]+=k; X3[g[:3]]+=1; C2[g[1:]]+=k; C1[g[2:]]+=k; uni[g[3]]+=k
    B2=Counter();B1=Counter()
    for g,k in C2.items(): B2[g[:2]]+=k; X2[g[:2]]+=1
    for g,k in C1.items(): B1[g[0]]+=k; X1[g[0]]+=1
    tot=sum(uni.values()); U={c:uni[c]/tot for c in AL}; out=[]
    P1={a+b:(C1[a+b]+X1[a]*U[b])/(B1[a]+X1[a]) for a in AL for b in AL}
    P2={a+b+c:(C2[a+b+c]+X2[a+b]*P1[b+c])/(B2[a+b]+X2[a+b]) if B2[a+b] else P1[b+c] for a in AL for b in AL for c in AL}
    for a in AL:
        for b in AL:
            for c in AL:
                h=a+b+c;n=C3[h];x=X3[h]
                for d in AL: out.append(math.log((C[h+d]+x*P2[b+c+d])/(n+x) if n else P2[b+c+d]))
    out+=[U[c] for c in AL]
    open(sys.argv[1],'wb').write(struct.pack(f'{len(out)}f',*out)); print('ok',tot)
