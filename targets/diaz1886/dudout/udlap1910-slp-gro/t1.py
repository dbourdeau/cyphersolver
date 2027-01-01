"""T1. usage: python3 -I -B t1.py pairs.tsv : table from 2790 and the first halves of 4976 and 5087, applied to the second halves."""
import random,sys,collections
R=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8')][1:]
half={'4976':8,'5087':5}
tr=[r for r in R if r[0]=='2790' or (r[0] in half and int(r[1])<=half[r[0]])]
te=[r for r in R if r[0] in half and int(r[1])>half[r[0]]]
K={r[2].rstrip('?'):r[3] for r in tr if r[3]!='?'}
def s(k): return sum(k.get(r[2])==r[3] for r in te)
ev=[r for r in te if r[2] in K]; g=random.Random(19101124); w=[]
for _ in range(200):
    v=list(K.values()); g.shuffle(v); w.append(s(dict(zip(K,v))))
print('table',len(K),'reserve',len(te),'evaluable',len(ev),[r[2] for r in ev],'equal',s(K),'best of 200',max(w),'power',len(ev)>=10)
c=collections.defaultdict(list)
for r in R: c[r[2].rstrip('?')].append((r[0],r[3]))
print('repeated numbers',{k:v for k,v in c.items() if len(v)>1})
a={r[2] for r in R if r[0]=='3887'}; b={r[2] for r in R if r[0]!='3887'}
print('raw numbers shared by the two governors',sorted(a&b),'distinct SLP',len(b),'GRO',len(a))
