#!/usr/bin/env python3
"""sofia548_control.py TEXT...: control for the reading of Sofia NB 548 f. 74v.
Key = Greek numeral reversal + shch>b. The new word choъiѳ > mlъva also needs ch>m, a letter the key does not give.
Corpus = words of the OCR texts given. A 'hit' is a decode that is a corpus word (count >= MIN), after folding spelling.
1 fake words: letters drawn from the note itself, same length, ch-type wild card allowed for one letter kind
2 whole note: the key's pairs shuffled at random; best number of long words found, with one extra free letter"""
import sys,re,random,collections
F=str.maketrans({'ѣ':'е','ы':'и','і':'и','ї':'и','й':'и','ѡ':'о','ѕ':'з','ѧ':'а','ѫ':'у','є':'е','ѳ':'ф','8':'у','$':'у','ь':'','ъ':'','ѿ':'о'})
W=collections.Counter(w.lower().translate(F) for f in sys.argv[1:] for w in re.findall(r"[А-Яа-яЀ-ӿ8$]+",open(f,encoding='utf8',errors='replace').read()))
NOTE='иновлѳ чоъиѳ щвѡѱь нъ ѱлизичи ѳѕѳзнеъ иъ ввѳмигочѳ блкѳвв8ъ гоѳзл вгилѕѳ'.split()
P=[('а','ѳ'),('в','и'),('г','з'),('д','ѕ'),('і','ч'),('к','п'),('л','о'),('м','ѯ'),('р','ц'),('с','ѡ'),('т','ѱ'),('8','х'),('щ','б')]
def key(ps): k={}; [k.update({a:b,b:a}) for a,b in ps]; return k
K=key(P); AL='абвгдежзиклмнопрстухцчшщюя'
def dec(w,k,x=None,y=None): return ''.join(y if c==x else k.get(c,c) for c in w).translate(F)
def wild(w,k,D):
    "is w a word with the key as it is, or with one letter kind read freely?"
    if dec(w,k) in D: return 'key'
    for x in set(w)-set('ъь'):
        for y in AL:
            if dec(w,k,x,y) in D: return x+'>'+y+' '+dec(w,k,x,y)
R=random.Random(1)
for MIN in (2,5,20):
    D={w for w,c in W.items() if c>=MIN and len(w)>=4}
    print('MIN',MIN,'dictionary',len(D),'mlva in corpus',W['млва'],'| decodes:',[(dec(w,K),dec(w,K) in D) for w in NOTE])
    pool=[c for w in NOTE for c in w if c not in 'ъь']; n=20000; a=b=0
    for _ in range(n):
        w=''.join(R.choice(pool) for _ in range(4)); w=w[:2]+'ъ'+w[2:]
        h=wild(w,K,D); b+=bool(h)
        a+=any(dec(w,K,w[0],y) in D for y in AL)
    print(' fake 4-letter words: first letter free',round(a/n,3),'| any one letter kind free',round(b/n,3))
def score(k,D):
    "words of the note (4+ letters) that decode with the key plus the best single free letter"
    best=0
    for x in [None]+sorted(set(''.join(NOTE))-set('ъь')):
        for y in (AL if x else ['']):
            best=max(best,sum(dec(w,k,x,y) in D for w in NOTE if len(w.strip('ъь'))>=4))
    return best
D={w for w,c in W.items() if c>=5 and len(w)>=4}
real=score(K,D); L=[c for p in P for c in p]; r=[]
for _ in range(1000):
    R.shuffle(L); r.append(score(key(list(zip(L[::2],L[1::2]))),D))
print('note: real key scores',real,'| shuffled keys',sorted(collections.Counter(r).items()))
