"""The 13 groups of the sample letter that no nearby word explains: tried again with looser rules, each against a control.
A: strict shapes (dots ignored), any clear word of the whole letter or list.   B: shapes a copyist confuses are merged.
Control: the same 13 groups dealt to each other's stretches at random (20,000 deals). Run: python -X utf8 unexplained13.py"""
import random
from collections import Counter
random.seed(3)
G={}
for g in ['بتثني','جحخ','دذ','رز','سش','صض','طظ','عغ','فق','هة']:
    for c in g: G[c]=g[0]
def strict(w): return [('Y' if c=='ى' or (c=='ي' and i==len(w)-1) else 'N' if c=='ن' and i==len(w)-1 and i else G.get(c,c)) for i,c in enumerate(w)]
M={'ع':'O','ف':'O','م':'O','د':'R','ر':'R','N':'ب','ط':'ص'}          # loops; d/r; final n = tooth; t./s.
def loose(w):
    s=[M.get(c,c) for c in strict(w)]
    if w[-1]=='م': s[-1]='R'                                            # final mim written with a straight tail, as in علم here
    return s
def sub(a,b): a,b=Counter(a),Counter(b); return all(b[k]>=v for k,v in a.items())
A='قال مولانا السلطان الملك الظاهر'.split(); B='وحلف له العسكر جميعه وخرج الامر ان يقبضوا'.split()
E='على فلان الدين وفلان الدين وينهبوا مالهم وبايع الامرا وسير رسول'.split(); F='الى المكان الفلانى وهو يريد ليستنجد عليهم بسبب'.split()
H='بعد تقبيل الارض وسال الله تعالى عفوا'.split(); K='الديوان الكريم واحسانه'.split()
LIST=[l.split('\t')[0] for l in open('key_words.tsv',encoding='utf-8').read().split('\n')[1:] if l]
S=[('لايد',A),('سعد',A),('طعس',A),('لكن',A),('حد',B),('طهم',B),('صهر',B),('عاكع',E),('بسم',E),('قاسد',F),('لعل',H),('صا',H),('هى',H)]
ALL=sum((A,B,E,F,H,K),[])
def own(f,codes): return sum(any(sub(f(c),f(w)) for w in ws) for c,(_,ws) in zip(codes,S))
for name,f in (('strict',strict),('loose',loose)):
    codes=[c for c,_ in S]; obs=own(f,codes); r=[]
    for _ in range(20000): c=codes[:]; random.shuffle(c); r.append(own(f,c))
    print(f'{name}: {obs} of 13 fit a word of their own stretch; dealt at random {sum(r)/len(r):.1f} on average, as many or more in {sum(x>=obs for x in r)/len(r):.0%}')
    for c,ws in S: print('  ',c,'| own stretch:',' '.join(w for w in ws if sub(f(c),f(w))) or '-','| elsewhere in the letter:',' '.join(w for w in ALL if w not in ws and sub(f(c),f(w))) or '-','| list:',' '.join(w for w in LIST if sub(f(c),f(w))) or '-')
