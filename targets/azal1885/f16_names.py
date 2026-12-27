"""Browne F. 16: is 51092 = Muhammad (92) + Taqi (510) more than chance? Persian men's names of the 19th c., one or two parts, letter sums written side by side."""
import random,itertools
random.seed(1)
AB={c:v for c,v in zip('ابجدهوزحطيكلمنسعفصقرشتثخذضظغ',list(range(1,10))+list(range(10,100,10))+list(range(100,1001,100)))}; AB.update({'ى':10,'آ':1,'ئ':10,'ة':5,'پ':2,'گ':20})
s=lambda w:sum(AB[c] for c in w if c!=' ')
F='محمد احمد على حسن حسين رضا تقى نقى باقر جعفر صادق كاظم مهدى هادى ابراهيم اسمعيل اسماعيل يحيى يوسف يعقوب موسى عيسى داود سليمان نصرالله فضل الله اسدالله فتح الله عبدالله روح الله لطف الله حبيب الله نورالله عبدالحسين عبدالكريم عبدالرحيم عبدالوهاب عبدالعلى عبدالمجيد عبدالحميد عبدالرحمن رحيم كريم مجيد حميد جواد قاسم اكبر اصغر قلى سعيد محمود مصطفى مرتضى ميرزا حاجى سيد ملا شيخ خليل جليل زين العابدين رضوان رجب رمضان شعبان صفر حيدر عباس اكرم اشرف كمال جمال جلال هاشم طاهر ناصر نصير مسيح جبرئيل ازل نبيل'
N=[]
raw=F.split(); i=0
while i<len(raw):
    if i+1<len(raw) and raw[i+1] in('الله','العابدين'): N.append(raw[i]+' '+raw[i+1]); i+=2
    else: N.append(raw[i]); i+=1
N=sorted(set(N)); S={n:s(n) for n in N}; print(len(N),'names; Muhammad',S['محمد'],'Taqi',S['تقى'],'Rizwan',s('رضوان'),'Subh-i Azal',s('صبح ازل'))
def ways(t):
    r=[n for n in N if str(S[n])==t]
    for k in range(1,len(t)):
        L,R=t[:k],t[k:]                       # read right to left: the right-hand number is the first name
        r+=[a+' '+b for a in N for b in N if a!=b and str(S[a])==R and str(S[b])==L]
    return r
print('51092:',ways('51092'))
T=[str(x) for x in range(10000,100000)]; idx={}
one={str(v) for v in S.values()}
hit=sum(1 for t in T if t in one or any(t[:k] in one and t[k:] in one for k in range(1,5))); print('all five-digit numbers that give some name or pair:',hit,'of',len(T),f'= {hit/len(T):.1%}')
M=sum(1 for t in T if any((t[k:]=='92' and t[:k] in one) for k in range(1,5))); print('that give Muhammad + a name:',M,f'= {M/len(T):.3%}')
