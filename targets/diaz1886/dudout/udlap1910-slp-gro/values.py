"""After the measurement. Joins the frozen pairs with the 1886 table by bands of constants chosen after the fact (see README).
usage: python3 -I -B values.py pairs.tsv KEY_FROZEN.tsv later_values.tsv"""
import collections,sys
K={}
for p,src in ((sys.argv[2],'KEY_FROZEN'),(sys.argv[3],'later values')):
    for l in open(p,encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if c[0].isdigit(): K.setdefault(int(c[0]),(c[1],src))
BANDS={'SLP':((1156,1334,961),(1341,4722,960),(5407,7106,951)),'GRO':((1856,2068,1706),(2151,2157,1716),(7272,7891,1835))}
REC={1172:'el',1219:'ig',1226:'io',1341:'ta',1307:'p',1213:'ia'}
R=collections.OrderedDict()
for l in list(open(sys.argv[1],encoding='utf-8'))[1:]:
    f,n,num,w,b,note=l.rstrip('\n').split('\t')
    if not num.rstrip('?').isdigit(): continue
    g='GRO' if f=='3887' else 'SLP'; x=int(num.rstrip('?'))
    e=R.setdefault((g,x),[w,[],num.endswith('?'),b]); e[1].append(f)
print('governor\tnumber\ttext_of_the_time\tnumber_1886\tword_1886\tsource_1886\tseen\tfolios\tremark')
N={('SLP',3428):'pencil: esta; the next group (115., last digit lost) should hold the end of estado',('SLP',1373):'pencil: v, for Usted',
('SLP',1375):'record: sirva; pencil looks like ve',('SLP',2385):'record: conmueve; the table gives conocer (with mark 3: conoce)',
('SLP',2534):'record: creer; the table gives creer with mark 1: creo',('GRO',7578):'record: tendrá; mark 49 is a conditional in the 1886 table: tendría',
('GRO',1868):'pencil: a; an with the next group o gives -ano',('GRO',2026):'pencil: no; see 1868',('GRO',2157):'2137 also possible',('SLP',4559):'4659 also possible'}
for (g,x),(w,f,d,b) in sorted(R.items()):
    c=[k for lo,hi,k in BANDS[g] if lo<=x<=hi]; base=x-c[0] if c else ''
    v=K.get(base,('-','-')) if base else ('-','-')
    r=N.get((g,x),''); 
    if w=='?': w='(Eligio Tapia, split not given)'
    print(g,str(x)+('?' if d else ''),w,base or '-',v[0],v[1],len(f),'+'.join(sorted(set(f))),r,sep='\t')
