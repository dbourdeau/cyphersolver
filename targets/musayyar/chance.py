import random
from collections import Counter
random.seed(1)
G={}
for g in ['بتثني','جحخ','دذ','رز','سش','صض','طظ','عغ','فق','هة','يى']:
    for c in g: G.setdefault(c,g[0])
G['ى']='ي~'; G['ي']='ب'   # dotless final ya kept apart, medial ya = tooth
def sk(w): return [('Y' if (c=='ى' or (c=='ي' and i==len(w)-1)) else ('N' if c=='ن' and i==len(w)-1 else G.get(c,c))) for i,c in enumerate(w)]
def fits(code,word): 
    a,b=Counter(sk(code)),Counter(sk(word)); return all(b[k]>=v for k,v in a.items())
# word list, ff. 73v-74r (views 164-165): pairs by position
L=[('الصاحب','صحب'),('الخليفه','فخه'),('القاضى','ضى'),('الروم','لر'),('الفرنج','نج'),('الخوارزميه','التتر'),('خوارج','حى'),('العرب','عر'),('متجمعه','معه'),('قيد','يد'),('سعى','سى'),('قتل','قت'),('مسك','مك'),('هرب','هر'),('خلص','خص'),('كابر','كر'),('مكسور','مر'),('مات','مت'),('داخل','خل'),('خارج','خج'),('مقيم','مم')]
def test(words,codes,score,n=20000):
    obs=score(codes); r=[]
    for _ in range(n): c=codes[:]; random.shuffle(c); r.append(score(c))
    return obs,sum(r)/n,max(r),sum(x>=obs for x in r)
W=[w for w,_ in L]; C=[c for _,c in L]
print('list, 21 pairs (drawings left out):',test(W,C,lambda c:sum(fits(x,w) for x,w in zip(c,W))))
print('misses:',[(w,c) for w,c in L if not fits(c,w)])
# sample letter: each written code group with the clear words of its own stretch (stretches.py)
from stretches import GROUPS as S, SECOND, BY_LINE
WI=[w for _,w in S]; CO=[c for c,_ in S]
f=lambda c:sum(any(fits(x,w) for w in ws) for x,ws in zip(c,WI))
print('letter,',len(S),'groups:',test(WI,CO,f))
for c,ws in S: print(c,[w for w in ws if fits(c,w)],end=' | ')
print()
# the same tests with the second reading's shapes where they differ: مل for قل, two teeth in تال (ببال), لهى for هى, كمن for كمر
CO2=[SECOND.get(c,c) for c in CO]
print('list, with خو for حى under خوارج:',test(W,[{'حى':'خو'}.get(c,c) for c in C],lambda c:sum(fits(x,w) for x,w in zip(c,W))))
print('letter, second reader\'s shapes:',test(WI,CO2,f))
# the same letter test with windows set by line only (own line, the one before, the one after), no choice of stretches
WL=[w for _,w in BY_LINE]; g=lambda c:sum(any(fits(x,w) for w in ws) for x,ws in zip(c,WL))
print('letter, windows by line:',test(WL,CO,g),'fit:',' '.join(c for c,w in BY_LINE if any(fits(c,x) for x in w)))
print("letter, windows by line, second reader's shapes:",test(WL,CO2,g))
