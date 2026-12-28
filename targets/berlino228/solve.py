import zipfile,re,math,random,collections,sys
random.seed(1)
z=zipfile.ZipFile('vd.zip');t=''
for n in z.namelist():
    if n.endswith('.txt'):t+=' '+z.read(n).decode('utf8')
t=re.sub('[\u064b-\u065f\u0670\u0640]','',t)
for a,b in zip('أإآٱىؤئة','ااااييوه'):pass
t=t.translate(str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ؤ':'و','ئ':'ي','ة':'ه','ء':None}))
w=re.findall('[ابجدهوزحطيكلمنسعفصقرشتثخذضظغ]+',t)
wc=collections.Counter(w)
extra="كاتبه كتبه الناسخ الخاطي المسكين الحقير جرجس مرقس بطرس بقطر ميخاييل غبريال القس القمص الشماس الراهب اذكر عبدك يارب ناقله اهتم الارخن المعلم تادرس يوحنا سنه شهدا الشهدا تاريخ كيهك برموده طوبه امشير برمهات بشنس بوونه ابيب مسري توت بابه هاتور صيام المقدس العذرا ابرام سمعان مرقوريوس اسطفانوس ارميا شنوده بشاي مقار انطونيوس".split()
for e in extra:wc[e]+=60
N=sum(wc.values())
cls={'1':'ايقغ','2':'بكر','3':'جلش','4':'دمت','5':'هنث','6':'وسخ','7':'زعذ','8':'حفض','9':'طصظ'}
enc={c:d for d,s in cls.items() for c in s}
idx=collections.defaultdict(list)
for x,c in wc.items():idx[''.join(enc[q] for q in x)].append((x,math.log(c/N)))
for k in idx:idx[k].sort(key=lambda a:-a[1])
UNK=-9.0
def best(s,keep=3):
    B=[[] for _ in range(len(s)+1)];B[0]=[(0,'')]
    for i in range(1,len(s)+1):
        c=[(a[0]+UNK-3,a[1]+' ?'+s[i-1]) for a in B[i-1]]
        for j in range(max(0,i-9),i):
            for x,l in idx.get(s[j:i],())[:3]:
                for a in B[j]:c.append((a[0]+l,a[1]+' '+x))
        c.sort(key=lambda a:-a[0]);B[i]=c[:keep]
    return B[-1]
if __name__=='__main__':
    L1='21253236124149511';L2='422916214242219'
    for nm,s in {'rtl':L1+L2,'ltr':L1[::-1]+L2[::-1],'l1':L1,'l2':L2,'l1r':L1[::-1],'l2r':L2[::-1]}.items():
        b=best(s);r=[best(''.join(random.sample(s,len(s))),1)[0][0] for _ in range(300)]
        m=sum(r)/300;sd=(sum((x-m)**2 for x in r)/300)**.5
        print(nm,s,[(round(a,1),x) for a,x in b]);print('  ctrl mean %.1f sd %.1f  frac>= %.3f'%(m,sd,sum(x>=b[0][0] for x in r)/300))
    p=''.join('يارب ارحم عبدك الخاطي كاتب هذا الكتاب'.split());s=''.join(enc[c] for c in p);print(s,best(s))
