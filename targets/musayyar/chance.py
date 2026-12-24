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
L=[('الصاحب','صحب'),('الخليفه','فخه'),('القاضى','ضى'),('الروم','لر'),('الفرنج','نج'),('الخوارزميه','التتر'),('خوارج','خو'),('العرب','عر'),('متجمعه','معه'),('قيد','يد'),('سعى','سى'),('قتل','قت'),('مسك','مك'),('هرب','هر'),('خلص','خص'),('كابر','كر'),('مكسور','مر'),('مات','مت'),('داخل','خل'),('خارج','خج'),('مقيم','مم')]
def test(words,codes,score,n=20000):
    obs=score(codes); r=[]
    for _ in range(n): c=codes[:]; random.shuffle(c); r.append(score(c))
    return obs,sum(r)/n,max(r),sum(x>=obs for x in r)
W=[w for w,_ in L]; C=[c for _,c in L]
print('list, 21 pairs (drawings left out):',test(W,C,lambda c:sum(fits(x,w) for x,w in zip(c,W))))
print('misses:',[(w,c) for w,c in L if not fits(c,w)])
# sample letter: each written code group with the clear words of its own and the neighbouring line (window fixed by place, not by fit)
A='قال مولانا السلطان الملك الظاهر'.split(); B='وحلف له العسكر جميعه وخرج الامر ان يقبضوا'.split()
E='على فلان الدين وفلان الدين وينهبوا مالهم وبايع الامرا وسير رسول'.split(); F='يريد يستنجد عليهم بسبب'.split(); H='وسال الله تعالى عفوا'.split(); K='الديوان الكريم واحسانه'.split()
S=[(c,A) for c in ['لايد','قل','سعد','طعس','لكن','هر']]+[(c,B) for c in ['مر','حد','سر','عه','طهم','صهر','را','صوا']]+[(c,E) for c in ['ور','عاكع','هب','مهم','بع','بسم']]+[(c,F) for c in ['قاسد','نجسد','علم']]+[(c,H) for c in ['لعل','صا','تال','هى','وع']]+[(c,K) for c in ['كمر','سنه']]
WI=[w for _,w in S]; CO=[c for c,_ in S]
f=lambda c:sum(any(fits(x,w) for w in ws) for x,ws in zip(c,WI))
print('letter,',len(S),'groups:',test(WI,CO,f))
for c,ws in S: print(c,[w for w in ws if fits(c,w)],end=' | ')
print()
# the same tests with the second reading's shapes where they differ: مل for قل, two teeth in تال (ببال), لهى for هى, كمن for كمر; حى for خو in the list
CO2=[{'قل':'مل','تال':'ببال','هى':'لهى','كمر':'كمن'}.get(c,c) for c in CO]
print('list, with حى for خو:',test(W,[{'خو':'حى'}.get(c,c) for c in C],lambda c:sum(fits(x,w) for x,w in zip(c,W))))
print('letter, second reader\'s shapes:',test(WI,CO2,f))
