"""Arabe 2702: do the digit titles decode to charm words under the printed key more than under shuffled keys?
Vocabulary = title words seen in clear in the same book (views 3-134), plus the plain nouns raiha, dirhams. Digits read right to left."""
import random
G=['ايقغ','بكر','جلش','دمت','هنث','وسخ','زعذ','حفض','طصظ']
V='''باب جلب محبه عطف تهييج عقد حل نوم لسان سفر زواج بغضه فرقه نقله خراب صداع راس رمد عين ضرس طحال حمي نزيف دم عقرب حيه بق نمل
سارق ابق ضايع قبول جاه رزق بيع دكان سجن مسجون قفل كنز دفين حجاب حرز صرع تلبيس كف مندل احراق تغوير بير ما ولد حمل طلق حصبه جدري
سعال جرب بواسير بول فالج جنون وسواس خوف سحر معقود مربوط جماع باه للجماع للجمع المراه الرجل النوم اللسان السارق الطحال للراس للرمد
رايحه دراهم تسليط ارسال هاتف خاتم وفق دعا قسم عزيمه فايده صفه نار شمع سراج بيضه شعر ملوك خصم عدو مرض سقم رحيل ظالم اظهار اخفا
كتابه حبر ذهب فضه نحاس رصاص'''.split()
T=[('23L a','224825'),('23L b','22333417'),('23L c','21233347'),('34L','332'),('47L a','21185'),('47L b','42154'),('53R','83'),
('61R a','798332'),('61R b, d; 132L','45113'),('61R c','714134215'),('67R','46319'),('73R (open)','33143')]
def enc(p): 
    m={c:str(p[i]) for i,g in enumerate(G) for c in g}; return lambda w:''.join(m[c] for c in w)
def split(d,W):
    # best cover: list of words whose codes concatenate to d; 'باب' may be written short, 22
    best={0:[]}
    for i in range(len(d)):
        if i in best:
            for c,ws in W.items():
                if d.startswith(c,i) and i+len(c) not in best: best[i+len(c)]=best[i]+[ws]
    return best.get(len(d))
def score(p,show=False):
    e=enc(p); W={}
    for w in V: W.setdefault(e(w),[]).append(w)
    W.setdefault(e('بب'),[]).append('ب[ا]ب')
    n=dg=0
    for k,d in T:
        s=split(d,W)
        if s: n+=1; dg+=len(d)
        if show: print(k,d,' + '.join('/'.join(x) for x in s) if s else '-')
    return dg,n
real=score(range(1,10),True); print('printed key: digits covered, titles:',real,'of',sum(len(d) for _,d in T),len(T))
random.seed(1); r=[score(random.sample(range(1,10),9)) for _ in range(4000)]
print('4000 shuffled keys: mean digits %.1f, best %d digits, best %d titles; as good as printed: %d'%(sum(x[0] for x in r)/4000,max(x[0] for x in r),max(x[1] for x in r),sum(x[0]>=real[0] for x in r)))
# alum / frankincense: chance that two repeated signs agree in unrelated words
D=[w for w in V if len(w)>=5]; h=t=0
for a in D:
    for b in D:
        if a!=b: t+=1; h+=(a[4]==b[0] and a[3]==b[2])
print('sign check: unrelated word pairs with the same two repeats: %d of %d'%(h,t))
