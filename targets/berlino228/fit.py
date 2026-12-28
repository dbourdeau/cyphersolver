import solve,random
enc=solve.enc;wc=solve.wc
E=lambda w:''.join(enc[c] for c in w)
print(E('كاتبه'),E('جرجس'))
L1='21253236124149511';L2='422916214242219'
# chance: any "scribe word" (<=1 edit) immediately followed by exact common Coptic name of >=4 letters
sw=[E(x) for x in 'كاتبه كاتب كتبه كتب ناسخه الناسخ نسخه ناقله نقله وكتب وكاتبه'.split()]
names='جرجس مرقس بطرس بقطر بولس تادرس يوحنا ميخاييل غبريال ابراهيم يعقوب يوسف داود سليمان منصور ابراهام شنوده باخوم مقار انطونيوس بشاي متاوس سمعان عبدالمسيح عبدالملاك فلتاوس حنا موسي عيسي سعدالله اسطفانوس اثناسيوس كيرلس مينا بشاره غطاس برسوم عبدالسيد رزقالله فرجالله نصرالله عوض صليب ميخايل يوانس قزمان ارميا اسحق سمويل لوقا توما دميان اسعد ابوالخير ابوالفضل'.split()
nm=[E(x) for x in names]
def ed1(a,b):
    if abs(len(a)-len(b))>1:return False
    if len(a)==len(b):return sum(x!=y for x,y in zip(a,b))<=1
    if len(a)>len(b):a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def hit(s):
    for i in range(len(s)):
        for n in nm:
            if len(n)>=4 and s.startswith(n,i):
                for l in range(3,8):
                    if i-l>=0 and any(len(w)>=5 and ed1(s[i-l:i],w) for w in sw):return True
    return False
random.seed(3);T=200000;k=0
full=[L1+L2,(L1[::-1]+L2[::-1])]
print([hit(x) for x in full])
for _ in range(T):
    s=''.join(random.sample(full[0],32));k+=hit(s)
print('chance per direction',k,'/',T)
rest='124149511'+L2
for i in range(len(rest)):
    for j in range(i+3,min(len(rest),i+9)+1):
        c=[(x,round(l,1)) for x,l in solve.idx.get(rest[i:j],())[:7]]
        if c:print(i,rest[i:j],c)
