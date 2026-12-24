import re,random,sys
import os
# Control for words_2728.tsv: decode the digits with the true key and with scrambled keys, count words found in an Arabic word list.
# Run: python control_2728.py [path to lang/corpora]   (needs the ar-*.txt corpora of the main checkout; not a blind test, see README)
V=dict(zip('ابجدهوزحط',[f'{i}.0' for i in range(1,10)])); V.update(zip('يكلمنسعفص',[f'{i}.1' for i in range(1,10)])); V.update(zip('قرشتثخذضظ',[f'{i}.2' for i in range(1,10)])); V['غ']='1.3'
inv={b:a for a,b in V.items()}
T='\n'.join('|'.join(l.rstrip('\n').split('\t')[i] for i in (0,1,3)) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'words_2728.tsv'),encoding='utf8').readlines()[1:])
C=(sys.argv[1] if len(sys.argv)>1 else 'C:/Users/dbour/cypher/lang/corpora').rstrip('/')+'/'
from collections import Counter
W=Counter()
def n(t): return re.sub('[\u064b-\u0652\u0670ـ]','',t).translate(str.maketrans('أإآٱىة','ااااиه'.replace('и','ي')))
for f in ['ar-ibn-nubata-diwan','ar-safadi-alhan','ar-safadi-kashf','ar-safi-hilli-diwan','ar-umari-tarif']:
    W.update(re.findall('[ء-ي]+',n(open(C+f+'.txt',encoding='utf8').read())))
W.update(re.findall('[ء-ي]+',n(open(C+'ar-classical-poetry.txt',encoding='utf8').read(30_000_000))))
lex={w for w,c in W.items() if c>=5}
it=sorted({l.split('|')[1] for l in T.splitlines() if "'" not in l and len(l.split('|')[1].split())>=3})
def sc(m): return sum(''.join(m[x] for x in d.split()) in lex for d in it)
print(len(lex),'lexicon;',len(it),'distinct words of 3+ digits; true key',sc(inv))
rnd=random.Random(1)
def dig():
    p=list('123456789'); rnd.shuffle(p); return {k:inv.get(p[int(k[0])-1]+k[1:],'غ') if k!='1.3' else 'غ' for k in inv}
def lev():
    # permute all letters freely
    v=list(inv.values()); rnd.shuffle(v); return dict(zip(inv,v))
for nm,g in (('digits shuffled',dig),('letters shuffled',lev)):
    s=[sc(g()) for _ in range(5000)]; print(nm,'mean %.1f max %d'%(sum(s)/len(s),max(s)))
sw={k:inv[k[0]+'.'+{'0':'1','1':'2','2':'0'}[k[2]]] if k!='1.3' else 'غ' for k in inv}
print('dots shifted',sc(sw)); print('not in lexicon:',[ ''.join(inv[x] for x in d.split()) for d in it if ''.join(inv[x] for x in d.split()) not in lex])
