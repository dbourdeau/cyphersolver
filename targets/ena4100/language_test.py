# language test: words in Hebrew letters (alternatives in []), against word forms and joined word pairs of a language
import bz2,re,sys,random,unicodedata,collections
L={'ber':'Berber mixed','kab':'Kabyle','shi':'Tashelhit','zgh':'Std Moroccan','rif':'Tarifit','ara':'Arabic','heb':'Hebrew','tur':'Turkish','pes':'Persian','ell':'Greek','ita':'Italian','spa':'Spanish','fra':'French','por':'Portuguese','hau':'Hausa','swh':'Swahili','ind':'Indonesian','fin':'Finnish','hun':'Hungarian','kmr':'Kurdish','aze':'Azeri'}
def lat(s):
    s=s.lower(); return s
G=dict(zip('αβγδεζηθικλμνξοπρσςτυφχψω',['a','b','g','d','e','z','i','t','i','k','l','m','n','ks','o','p','r','s','s','t','i','f','x','ps','o']))
T=dict(zip('ⴰⴱⴳⴷⴹⴻⴼⴽⵀⵃⵄⵅⵇⵉⵊⵍⵎⵏⵓⵔⵕⵖⵙⵚⵛⵜⵟⵡⵢⵣⵥⵯ',['a','b','g','d','ḍ','e','f','k','h','ḥ','ɛ','x','q','i','j','l','m','n','u','r','r','ɣ','s','ṣ','c','t','ṭ','w','y','z','z','']))
P=dict(zip('ابپتثجچحخدذرزژسشصضطظعغفقکكگلمنوهیيىةءأإآئؤ',['A','b','p','t','t','j','c','ḥ','x','d','d','r','z','z','s','c','ṣ','d','ṭ','ṭ','ɛ','ɣ','f','q','k','k','g','l','m','n','W','h','Y','Y','Y','t','','A','A','A','','']))
H=dict(zip('אבגדהוזחטיכךלמםנןסעפףצץקרשת',['A','b','g','d','h','W','z','ḥ','ṭ','Y','k','k','l','m','m','n','n','s','ɛ','p','p','ṣ','ṣ','q','r','c','t']))
def norm(w,l):
    w=w.lower()
    M={'ell':G,'zgh':T,'ara':P,'pes':P,'heb':H}.get(l)
    if l=='zgh': return ''.join(T.get(c,'') for c in w)
    if M:
        if l=='ell': w=''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c))
        return ''.join(M.get(c,'') for c in w)
    if l in('ber','kab','shi','rif'):
        w=w.replace('ε','ɛ').replace('γ','ɣ').replace('ʷ','').replace('ğ','j').replace('ǧ','j').replace('č','c').replace('ṛ','r').replace('ẓ','z').replace('ḍ','ḍ')
        w={'shi':w}.get(l,w); return re.sub(r'[^a-zɣɛḥḍṭṣ]','',w)
    w=w.replace('ğ','ɣ').replace('ş','c').replace('ç','c').replace('ı','i').replace('ch','c').replace('sh','c').replace('gh','ɣ').replace('qu','k')
    w=''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c))
    w=w.replace('v','w').replace('p','f')
    if l in('ita','spa','fra','por','hun','fin','ind','hau','swh','tur','aze','kmr'): w=re.sub(r'c(?=[aou])','k',w) if l in('ita','spa','fra','por') else w
    return re.sub(r'[^a-zɣɛḥḍṭṣ]','',w)
# Hebrew letter -> allowed plaintext consonant classes
C={'ב':'b','ג':'ɣgj','ד':'dḍ','ה':'h','ז':'z','ח':'ḥ','ט':'ṭtḍ','כ':'kx','ך':'kx','ל':'l','מ':'m','ם':'m','נ':'n','ן':'n','ס':'sṣ','ע':'ɛɣ','פ':'fp','צ':'ṣs','ק':'q','ר':'r','ש':'c','ת':'t','י':'y','ו':'w'}
V={'א':'aA','י':'iY','ו':'uoW'}
def rx(word):
    """word = list of strings of alternatives. every full vowel must be written; e is free; doubling is free"""
    o='^'
    for i,a in enumerate(word):
        alts=[]
        for h in a:
            if h in C: alts.append('['+C[h]+']{1,2}')
            if h in V: alts.append('['+V[h]+']')
            if h=='א' and i==0: alts.append('[aAeiYuoW]?(?=[iYuoWe])')
        o+='(?:'+'|'.join(alts)+')e?'
    return re.compile(o+'$')
def forms(l,n):
    c=collections.Counter()
    k=0
    for line in bz2.open(f'tat/{l}.tsv.bz2','rt',encoding='utf8'):
        p=line.rstrip('\n').split('\t')
        if len(p)<3: continue
        w=[norm(x,l) for x in re.split(r'[\s\-.,;:!?"«»()\u2019\']+',p[2])]; w=[x for x in w if x]
        c.update(w); c.update(a+b for a,b in zip(w,w[1:]))
        k+=len(w)
        if k>150000: break
    return set(x for x,_ in c.most_common(n)),k,len(c)
def parse(s):
    r=[]
    for w in s.split():
        r.append(re.findall(r'\[([^\]]+)\]|(.)',w)); r[-1]=[a or b for a,b in r[-1]]
    return r
if __name__=='__main__':
    txt=open(sys.argv[1],encoding='utf8').read()
    W=[w for w in parse(txt) if len(w)>=int(sys.argv[2]) ]
    print(len(W),'words tested'); rnd=random.Random(5)
    S=[]
    for _ in range(int(sys.argv[3])):
        q=[]
        for w in W:
            h,t=(w[:1],w[1:]) if w[0]=='א' else ([],w[:]); t=t[:]; rnd.shuffle(t); q.append(h+t)
        S.append(q)
    for l in L:
        F,k,c=forms(l,int(sys.argv[4])); big='\n'.join(F)
        def cnt(ws):
            m=[]
            for w in ws:
                r=re.compile(rx(w).pattern,re.M); f=r.search(big); m.append(f.group(0) if f else None)
            return m
        m=cnt(W); n=sum(x is not None for x in m); sc=[sum(x is not None for x in cnt(q)) for q in S]
        mu=sum(sc)/len(sc); sd=(sum((x-mu)**2 for x in sc)/len(sc))**.5 or 1
        print(f'{L[l]:14s} words {k:7d} forms {len(F):6d}  matched {n:2d}/{len(W)}  shuffled {mu:4.1f} z {(n-mu)/sd:5.1f} |',' '.join(x for x in m if x))
