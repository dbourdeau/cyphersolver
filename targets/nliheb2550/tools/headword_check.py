"""Do the glosses agree with the King James renderings of THEIR headword more often than with those of other headwords?
usage: headword_check.py <dir of TSVs> [strongs rows.json]   (rows: [consonants, H-number, kjv renderings])"""
import sys,glob,json,re,random,statistics
D=sys.argv[1]; R=sys.argv[2] if len(sys.argv)>2 else 'strongs/rows.json'
fin=str.maketrans('ךםןףץ','כמנפצ')
def cons(w): return re.sub('[^א-ת]','',w).translate(fin)
def weak(w): return w[:1]+re.sub('[וי]','',w[1:]) if len(w)>2 else w
def red(w):                       # root skeleton: weak letters and doubled last radical dropped
    w=weak(w); return w[:-1] if len(w)>2 and w[-1]==w[-2] else (w[:-1] if len(w)>2 and w[-1]=='ה' else w)
STOP=set('the and with that from have which such unto into upon make made being self things thing idiom phrase compare name names above like also very some more than then this'.split())
def words(t): return {x[:5] for x in re.findall('[a-z]{3,}',t.lower()) if x not in STOP}
S={}
for w,k,v in json.load(open(R,encoding='utf8')):
    S.setdefault(red(cons(w)),set()).update(words(v))
rows=[]
for f in sorted(glob.glob(D+'/*.tsv')):
    for l in open(f,encoding='utf8').read().split('\n')[1:]:
        c=l.rstrip('\r').split('\t')
        if len(c)<4: continue
        g=words(re.sub(r'\[[^\]]*\]',' ',c[3])); h=red(cons(c[1].split()[0] if c[1].split() else ''))
        if g and h in S and S[h]: rows.append((f,c[0],h,g,c[3]))
def score(hs): return sum(bool(S[h]&r[3]) for h,r in zip(hs,rows))/len(rows)
hs=[r[2] for r in rows]; s=score(hs); rnd=random.Random(1); ctl=[]
for _ in range(200):
    q=hs[:]; rnd.shuffle(q); ctl.append(score(q))
print(f'rows tested {len(rows)}; match own headword {s:.3f}; shuffled mean {statistics.mean(ctl):.3f}, best of 200 {max(ctl):.3f}')
if '-v' in sys.argv:
    for h,r in zip(hs,rows):
        if not S[h]&r[3]: print(r[0][-9:],r[1],h,'|',r[4],'|',' '.join(sorted(S[h]))[:80])
