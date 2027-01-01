"""restricted.py TEXT: lines written almost only with the first nine or ten letters (the dotted numeral alphabet of T-S AS 205.186), and Coptic/odd signs"""
import sys,re,collections
FIN=str.maketrans('ךםןףץ','כמנפצ'); page='';n=0
for l in open(sys.argv[1],encoding='utf-8'):
    if l.startswith('==> '): page=l[4:49];n=0;continue
    n+=1; x=re.sub('[^א-ת]','',l.translate(FIN))
    if len(x)>=12:
        r=sum(c in 'אבגדהוזחט' for c in x)/len(x)
        if r>=.92 and len(set(x))>=6: print(page,n,l.strip()[:140],sep='\t')
