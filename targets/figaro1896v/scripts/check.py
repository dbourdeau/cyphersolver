# checks: (1) which alphabet shift turns the odd words into French, (2) first word = weekday, (3) second word = running number
import sys,re,random,datetime,collections,unicodedata
T=unicodedata.normalize('NFD',open(sys.argv[1],encoding='utf-8',errors='replace').read().lower());T=''.join(c for c in T if not unicodedata.combining(c))
V=collections.Counter(re.findall('[a-z]+',T))
W='yhliony zionaly muay lhoay rhhm zyl zlcmyol wbuox xicanm licm joc utay nbyke mudy hycay pcyh myvyl zuvly nyvro'.split()
sh=lambda w,k:''.join(chr((ord(c)-97+k)%26+97) for c in w)
J=set(V)|{'enroute'}
for k in range(26):
    h=[sh(w,k) for w in W if V[sh(w,k)]>=5 or sh(w,k)=='enroute'];print('shift',k,len(h),h if len(h)>1 else '')
L=[l.split() for l in open('transcription.txt',encoding='utf-8')];day=dict(zip(['tue','wed','thu','fri','sat','sun'],'bcdfgj'))
p=[(day.get(datetime.date(1896,int(l[0][:2]),int(l[0][2:4])).strftime('%a').lower()),l[1].lower()[1]) for l in L if re.fullmatch('a[bcdfgjk]o',l[1].lower())]
print('weekday',sum(a==b for a,b in p),'of',len(p));random.seed(1);b=[y for _,y in p];m=0
for _ in range(20000):random.shuffle(b);m=max(m,sum(a==y for (a,_),y in zip(p,b)))
print('best of 20000 shuffles',m)
C='bcdfgjklmnprstvxz';o=[]
for l in L:
    for w in l[1:]:
        x=re.fullmatch('(ba)(.)o|(be)(.)a|(bi)(.)u|(bo)(.)i',w.lower())
        if x:
            g=[y for y in x.groups() if y];o.append((l[0],w,'ba be bi bo'.split().index(g[0])*17+C.index(g[1])+1))
print(o);print('steps down',sum(b[2]<a[2] for a,b in zip(o,o[1:])),'of',len(o)-1)
