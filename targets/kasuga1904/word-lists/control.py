import sys,pathlib,random,re
IROHA='イロハニホヘトチリヌルヲワカヨタレソツネナラムウヰノオクヤマケフコエテアサキユメミシヱヒモセス'
def rank(k): return IROHA.index('ヲ' if k=='オ' else k)
R=[l.split('\t') for l in pathlib.Path(sys.argv[1]).read_text(encoding='utf-8').splitlines()[1:]]
R=[r for r in R if r[10] in ('fits','conflict')]
sl=[tuple(sorted(rank(re.search(r'\[(.)\]$',r[i]).group(1)) for i in (8,9))) for r in R]; ks=[rank(r[5]) for r in R]
obs=sum(a<=k<=b for (a,b),k in zip(sl,ks)); rnd=random.Random(1904); sim=[]
for _ in range(2000):
    q=ks[:]; rnd.shuffle(q); sim.append(sum(a<=k<=b for (a,b),k in zip(sl,q)))
sim.sort(); print(f'kana check: {obs} of {len(R)} fit; shuffled kana: median {sim[1000]}, max {sim[-1]}')
